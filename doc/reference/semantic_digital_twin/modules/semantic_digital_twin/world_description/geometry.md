[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.world_description.geometry`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py) (2194 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 16 classes, 0 top-level functions, 136 total functions/methods (129 active, 3 test-only, 4 unreferenced)

## Overview

Implements geometric and visual primitives (`Color`, `Scale`, `Shape`, `Box`, `Sphere`, `Cylinder`, `Mesh`, `CoordinateBounds`, `AxisAlignedBox`, `VolumetricBoundingBox`, `PlanarBoundingBox`) with trimesh loading/exporting, UV/texture helpers, slab clipping, and bounding-box frame transforms.

> **Module docstring:** The shapes of bodies, with their colors, textures, meshes and scales.

## Contents

- **Classes:** [`Color`](#class-color) (28 methods), [`Texture`](#class-texture) (1 methods), [`SurfaceFinish`](#class-surfacefinish) (0 methods), [`MeshFileFormat`](#class-meshfileformat) (0 methods), [`_MeshGeometry`](#class-_meshgeometry) (0 methods), [`TrimeshMetadataKey`](#class-trimeshmetadatakey) (0 methods), [`Scale`](#class-scale) (7 methods), [`Shape`](#class-shape) (11 methods), [`Mesh`](#class-mesh) (24 methods), [`Sphere`](#class-sphere) (3 methods), [`Cylinder`](#class-cylinder) (4 methods), [`Box`](#class-box) (3 methods), [`CoordinateBounds`](#class-coordinatebounds) (1 methods), [`AxisAlignedBox`](#class-axisalignedbox) (15 methods), [`VolumetricBoundingBox`](#class-volumetricboundingbox) (23 methods), [`PlanarBoundingBox`](#class-planarboundingbox) (16 methods)

## Classes

### Class `Color`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L71-L319`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L71-L319) | **Decorators:** `@dataclass(unsafe_hash=True)` | **Class references:** 50 prod, 50 test

A color stored in HSV with RGB channel access and independent opacity.

Channel values are normalized from zero to one. The default color is opaque white.
Equality and hashing compare the stored hue, saturation, value, and opacity.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `hue` | `float` | `0.0` | Position around the hue wheel, from zero inclusive to one exclusive. |
| `saturation` | `float` | `0.0` | Color saturation from zero to one inclusive. |
| `value` | `float` | `1.0` | Color value from zero to one inclusive. |
| `opacity` | `float` | `1.0` | Opacity from zero to one inclusive. |

#### `Color.set_rgb`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L99-L105`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L99-L105) (7 LOC)

```python
def set_rgb(self, red: float, green: float, blue: float) -> None
```

**Explanation:** Replace the color's RGB channels while preserving opacity.

**Parameters:**
- `red`: `float`
- `green`: `float`
- `blue`: `float`

**Returns:** `None`

**Implementation Details:**
- Key calls: `rgb_to_hsv`, `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:205 (Color.from_rgba)`

#### `Color.R`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L108-L112`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L108-L112) (5 LOC)

```python
@property
def R(self) -> float
```

**Explanation:** Red intensity in the RGB representation.

**Returns:** `float` — Returns `self.to_rgb()[0]`.

**Implementation Details:**
- Key calls: `self.to_rgb`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 6, tests: 13)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:610 (ShapeConverter._convert)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py:154 (ColorToRos2Converter.convert)`
- Test references: `test/robokudo_test/test_utils_o3d_helper.py:151 (TestUtilsO3DHelper.test_position_bounding_box_relative_to_target_rotation)`, `test/robokudo_test/test_utils_o3d_helper.py:169 (TestUtilsO3DHelper.test_position_bounding_box_relative_to_target_identity_transform)`, `test/robokudo_test/test_utils_o3d_helper.py:190 (TestUtilsO3DHelper.test_position_bounding_box_relative_to_target_non_identity_target_rotation)`, `test/robokudo_test/test_utils_o3d_helper.py:191 (TestUtilsO3DHelper.test_position_bounding_box_relative_to_target_non_identity_target_rotation)`, `test/robokudo_test/test_utils_o3d_helper.py:216 (TestUtilsO3DHelper.test_create_oriented_bounding_box_basic)` (+8 more)

#### `Color.G`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L115-L119`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L115-L119) (5 LOC)

```python
@property
def G(self) -> float
```

**Explanation:** Green intensity in the RGB representation.

**Returns:** `float` — Returns `self.to_rgb()[1]`.

**Implementation Details:**
- Key calls: `self.to_rgb`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 4)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:611 (ShapeConverter._convert)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py:154 (ColorToRos2Converter.convert)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_gazebo.py:218 (TestSingleModelParsing.test_parses_material_color)`, `test/semantic_digital_twin_test/test_geometry/test_color_hue_saturation_value.py:40 (test_rgba_factory_exposes_rgb_channels)`, `test/semantic_digital_twin_test/test_geometry/test_color_hue_saturation_value.py:61 (test_hue_saturation_value_exposes_rgb_channels)`, `test/semantic_digital_twin_test/test_ros/test_visualization_marker.py:160 (test_visualization_marker_tracy)`

#### `Color.B`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L122-L126`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L122-L126) (5 LOC)

```python
@property
def B(self) -> float
```

**Explanation:** Blue intensity in the RGB representation.

**Returns:** `float` — Returns `self.to_rgb()[2]`.

**Implementation Details:**
- Key calls: `self.to_rgb`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 4)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:612 (ShapeConverter._convert)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py:154 (ColorToRos2Converter.convert)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_gazebo.py:218 (TestSingleModelParsing.test_parses_material_color)`, `test/semantic_digital_twin_test/test_geometry/test_color_hue_saturation_value.py:40 (test_rgba_factory_exposes_rgb_channels)`, `test/semantic_digital_twin_test/test_geometry/test_color_hue_saturation_value.py:61 (test_hue_saturation_value_exposes_rgb_channels)`, `test/semantic_digital_twin_test/test_ros/test_visualization_marker.py:161 (test_visualization_marker_tracy)`

#### `Color.A`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L129-L133`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L129-L133) (5 LOC)

```python
@property
def A(self) -> float
```

**Explanation:** Opacity of the color.

**Returns:** `float` — Returns `self.opacity`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 6)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:613 (ShapeConverter._convert)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py:154 (ColorToRos2Converter.convert)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_gazebo.py:218 (TestSingleModelParsing.test_parses_material_color)`, `test/semantic_digital_twin_test/test_geometry/test_color.py:19 (test_a_hex_string_without_an_alpha_pair_is_fully_opaque)`, `test/semantic_digital_twin_test/test_geometry/test_color.py:23 (test_a_fourth_pair_of_digits_names_the_opacity)`, `test/semantic_digital_twin_test/test_geometry/test_color_hue_saturation_value.py:40 (test_rgba_factory_exposes_rgb_channels)`, `test/semantic_digital_twin_test/test_geometry/test_color_hue_saturation_value.py:61 (test_hue_saturation_value_exposes_rgb_channels)` (+1 more)

#### `Color.to_rgba`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L135-L139`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L135-L139) (5 LOC)

```python
def to_rgba(self) -> tuple[float, float, float, float]
```

**Explanation:** Return RGB channels followed by opacity.

**Returns:** `tuple[float, float, float, float]` — Returns `(*self.to_rgb(), self.opacity)`.

**Implementation Details:**
- Key calls: `self.to_rgb`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 6, tests: 9)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:369 (ColoredShape._face_colors)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:979 (Mesh.mesh)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1344 (Sphere.mesh)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1391 (Cylinder.mesh)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1436 (Box.mesh)`
- Test references: `test/semantic_digital_twin_test/test_geometry/test_color_construction.py:36 (test_rgba_factory_accepts_explicit_channels)`, `test/semantic_digital_twin_test/test_geometry/test_color_construction.py:43 (test_default_color_is_opaque_white)`, `test/semantic_digital_twin_test/test_geometry/test_color_hue_saturation_value.py:25 (test_reading_rgb_preserves_stored_hue_saturation_value)`, `test/semantic_digital_twin_test/test_geometry/test_color_hue_saturation_value.py:40 (test_rgba_factory_exposes_rgb_channels)`, `test/semantic_digital_twin_test/test_geometry/test_color_hue_saturation_value.py:60 (test_hue_saturation_value_exposes_rgb_channels)` (+4 more)

#### `Color.to_rgb`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L141-L145`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L141-L145) (5 LOC)

```python
def to_rgb(self) -> tuple[float, float, float]
```

**Explanation:** Converts the color's internally stored normalized HSV coordinates (`self.hue`, `self.saturation`, `self.value`) into a `(red, green, blue)` float tuple in `[0.0, 1.0]` using `hsv_to_rgb`. Used across visualization, URDF/MJCF exporters, and color conversion methods.

**Contract (Docstring):** Return RGB channels converted from the stored HSV coordinates.

**Returns:** `tuple[float, float, float]`

**Implementation Details:**
- Key calls: `hsv_to_rgb`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 5, dynamic: 2, tests: 3)
- Cross-package callers: `robokudo/src/robokudo/annotators/foundation_pose.py:484 (PoseVisualization.posed_mesh)`, `robokudo/src/robokudo/annotators/foundation_pose.py:495 (PoseVisualization.blue_green_red_bytes)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:112 (Color.R)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:119 (Color.G)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:126 (Color.B)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:139 (Color.to_rgba)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:181 (Color.to_hex)`
- Test references: `test/robokudo_test/test_open_vocabulary_object_detection_annotator.py:321 (test_visualize_objects_draws_roi_mask_without_mutating_source)`, `test/semantic_digital_twin_test/test_geometry/test_color.py:15 (test_a_hex_string_names_one_channel_per_pair_of_digits)`, `test/semantic_digital_twin_test/test_geometry/test_color_hue_saturation_value.py:24 (test_reading_rgb_preserves_stored_hue_saturation_value)`

#### `Color.opencv_maximum_channel_value`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L148-L150`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L148-L150) (3 LOC)

```python
@classproperty
def opencv_maximum_channel_value(cls) -> int
```

**Explanation:** Classproperty returning the maximum 8-bit unsigned integer channel value (`255`, via `np.iinfo(np.uint8).max`) used when scaling saturation and value channels to/from OpenCV `HSV_FULL` images.

**Contract (Docstring):** Largest channel value in an 8-bit OpenCV HSV_FULL image.

**Returns:** `int`

**Implementation Details:**
- Key calls: `np.iinfo`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 5, dynamic: 0, tests: 1)
- Cross-package callers: `robokudo/src/robokudo/annotators/foundation_pose.py:494 (PoseVisualization.blue_green_red_bytes)`, `robokudo/src/robokudo/annotators/image_cluster_extractor.py:256 (ImageClusterExtractor._threshold_color_image)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:155 (Color.opencv_hue_channel_count)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:165 (Color.from_opencv_hue_saturation_value_full)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:164 (Color.from_opencv_hue_saturation_value_full)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:173 (Color.to_opencv_hue_saturation_value_full)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:172 (Color.to_opencv_hue_saturation_value_full)`
- Test references: `test/robokudo_test/test_foundation_pose.py:995 (test_axes_are_drawn_in_color_image_pixels_from_the_depth_image_calibration)`

#### `Color.opencv_hue_channel_count`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L153-L155`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L153-L155) (3 LOC)

```python
@classproperty
def opencv_hue_channel_count(cls) -> int
```

**Explanation:** Number of hue steps in one turn of an 8-bit OpenCV HSV_FULL image.

**Returns:** `int` — Returns `cls.opencv_maximum_channel_value + 1`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:163 (Color.from_opencv_hue_saturation_value_full)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:171 (Color.to_opencv_hue_saturation_value_full)`

#### `Color.from_opencv_hue_saturation_value_full`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L158-L166`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L158-L166) (9 LOC)

```python
@classmethod
def from_opencv_hue_saturation_value_full(cls, hue: int, saturation: int, value: int) -> Self
```

**Explanation:** Factory classmethod that constructs a `Color` from OpenCV 8-bit `HSV_FULL` integer channels (`hue`, `saturation`, `value`), normalizing `hue` by `opencv_hue_channel_count` and `saturation`/`value` by `opencv_maximum_channel_value`. Used in perception pipelines such as `robokudo`.

**Contract (Docstring):** Create a color from OpenCV's 8-bit HSV_FULL channels.

**Parameters:**
- `hue`: `int`
- `saturation`: `int`
- `value`: `int`

**Returns:** `Self`

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (4 sites) (cross-pkg: 4, intra-pkg: 0, dynamic: 0, tests: 2)
- Cross-package callers: `robokudo/src/robokudo/annotators/image_cluster_extractor.py:133 (Parameters.__init__)`, `robokudo/src/robokudo/annotators/image_cluster_extractor.py:139 (Parameters.__init__)`, `robokudo/src/robokudo/annotators/image_cluster_extractor.py:162 (Parameters.__init__)`, `robokudo/src/robokudo/annotators/image_cluster_extractor.py:159 (Parameters.__init__)`
- Test references: `test/semantic_digital_twin_test/test_geometry/test_color_opencv.py:16 (test_last_hue_bin_precedes_wraparound)`, `test/semantic_digital_twin_test/test_geometry/test_color_opencv.py:28 (test_channel_conversion_preserves_each_byte_value)`

#### `Color.to_opencv_hue_saturation_value_full`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L168-L174`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L168-L174) (7 LOC)

```python
def to_opencv_hue_saturation_value_full(self) -> tuple[int, int, int]
```

**Explanation:** Converts the color's normalized HSV coordinates into OpenCV 8-bit `HSV_FULL` integer channels `(hue, saturation, value)`, truncating `hue * opencv_hue_channel_count` to `int` and rounding `saturation` and `value` scaled by `opencv_maximum_channel_value`. Opacity is excluded.

**Contract (Docstring):** Return OpenCV's 8-bit HSV_FULL channels, excluding opacity.

**Returns:** `tuple[int, int, int]`

**Implementation Details:**
- Key calls: `int`, `round`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 0, dynamic: 0, tests: 2)
- Cross-package callers: `robokudo/src/robokudo/annotators/image_cluster_extractor.py:235 (ImageClusterExtractor._threshold_color_image)`, `robokudo/src/robokudo/annotators/image_cluster_extractor.py:238 (ImageClusterExtractor._threshold_color_image)`
- Test references: `test/semantic_digital_twin_test/test_geometry/test_color_opencv.py:32 (test_channel_conversion_preserves_each_byte_value)`, `test/semantic_digital_twin_test/test_geometry/test_color_opencv.py:45 (test_half_saturation_rounds_to_nearest_channel_value)`

#### `Color.to_hex`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L176-L182`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L176-L182) (7 LOC)

```python
def to_hex(self, prefix: str='#') -> str
```

**Explanation:** Formats the color's RGB channels (excluding opacity) as an uppercase six-digit hexadecimal string prefixed by `prefix` (default `'#'`), converting via `to_rgb()` and rounding each channel to `[0, 255]`. Used by plotting and visualization adapters.

**Contract (Docstring):** Return two hexadecimal digits per RGB channel, excluding opacity.

**Parameters:**
- `prefix`: `str` = `'#'`

**Returns:** `str`

**Implementation Details:**
- Key calls: `''.join`, `round`, `self.to_rgb`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (4 sites) (cross-pkg: 4, intra-pkg: 0, dynamic: 5, tests: 12)
- Cross-package callers: `cramph/src/cramph/plotters/gantt_chart_plotter.py:424 (HistoryGanttChartPlotter._draw_block)`, `cramph/src/cramph/plotters/graphviz.py:281 (StatechartGraphviz._build_condition_row)`, `cramph/src/cramph/plotters/graphviz.py:334 (StatechartGraphviz._color_term)`, `cramph/src/cramph/plotters/graphviz.py:619 (StatechartGraphviz._add_dependency_edge)`
- Test references: `test/cramph_test/test_statechart/test_graphviz_plotter.py:411 (test_condition_term_is_colored_by_the_value_of_the_term)`, `test/cramph_test/test_statechart/test_graphviz_plotter.py:436 (test_condition_term_is_colored_when_its_node_name_reads_as_an_operator)`, `test/cramph_test/test_statechart/test_graphviz_plotter.py:453 (test_condition_without_terms_is_spelled_out)`, `test/cramph_test/test_statechart/test_graphviz_plotter.py:456 (test_condition_without_terms_is_spelled_out)`, `test/cramph_test/test_statechart/test_graphviz_plotter.py:480 (test_condition_boolean_constants_coloring_in_running_state)` (+7 more)

#### `Color.from_list`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L185-L191`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L185-L191) (7 LOC)

```python
@classmethod
def from_list(cls, color: Sequence[float]) -> Self
```

**Explanation:** Create a color from three RGB or four RGBA channels.

**Parameters:**
- `color`: `Sequence[float]`

**Returns:** `Self` — Returns `cls.from_rgba(*color)`.

**Implementation Details:**
- Key calls: `cls.from_rgba`, `len`, `InvalidColorChannelCount`
- Raises: `InvalidColorChannelCount`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:223 (Color.from_hex)`
- Test references: `test/semantic_digital_twin_test/test_geometry/test_color_hue_saturation_value.py:69 (test_invalid_channel_count_raises_color_exception)`

#### `Color.from_rgba`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L194-L206`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L194-L206) (13 LOC)

```python
@classmethod
def from_rgba(cls, red: float=1.0, green: float=1.0, blue: float=1.0, opacity: float=1.0) -> Self
```

**Explanation:** Factory classmethod that constructs a `Color` from normalized `[0.0, 1.0]` `red`, `green`, `blue`, and `opacity` values by setting `opacity` and calling `color.set_rgb(red, green, blue)` to convert RGB into the internal HSV representation. One of the most frequently called cross-package helpers across `coraplex` demos, `semantic_digital_twin`, and tests.

**Contract (Docstring):** Create a color from normalized RGB channels and independent opacity.

**Parameters:**
- `red`: `float` = `1.0`
- `green`: `float` = `1.0`
- `blue`: `float` = `1.0`
- `opacity`: `float` = `1.0`

**Returns:** `Self`

**Implementation Details:**
- Key calls: `color.set_rgb`, `cls`, `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (35 sites) (cross-pkg: 35, intra-pkg: 26, dynamic: 1, tests: 42)
- Cross-package callers: `coraplex/demos/coraplex_real_tracy/demo.py:114 (<module>)`, `coraplex/demos/coraplex_real_tracy/demo.py:106 (<module>)`, `coraplex/demos/coraplex_real_tracy/demo.py:98 (<module>)`, `coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py:371 (ShapeSortingBoard)`, `coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py:378 (ShapeSortingBoard)`, `coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py:386 (ShapeSortingBoard)` (+29 more)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:728 (GazeboParser.parse_color)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py:498 (MJCFParser.parse_geom)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py:572 (MJCFParser.parse_geom)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py:953 (MJCFParser.parse_tendons)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:1416 (MujocoTendon)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py:187 (ColorToSemDTConverter.convert)` (+20 more)
- Test references: `test/experiments_test/test_sage10k.py:56 (wall_door_handle_world)`, `test/experiments_test/test_sage10k.py:48 (wall_door_handle_world)`, `test/experiments_test/test_sage10k.py:73 (wall_door_handle_world)`, `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:211 (test_external_collision_avoidance_battle)`, `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:228 (test_external_collision_avoidance_battle)` (+37 more)

#### `Color.from_hex`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L209-L228`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L209-L228) (20 LOC)

```python
@classmethod
def from_hex(cls, hex_color: str, prefix: str='#', pattern: str='(?:[0-9a-fA-F]{2}){3,4}') -> Self
```

**Explanation:** Factory classmethod that parses a 6-digit RGB or 8-digit RGBA hexadecimal string `hex_color` (stripping `prefix`, default `'#'`) into a `Color`. It validates the stripped digits against `pattern`, raises `MalformedHexColor` on mismatch, converts each hex byte pair to `[0.0, 1.0]`, and delegates to `cls.from_list`. Used across `coraplex` and visualization configs.

**Contract (Docstring):** Read RGB or RGBA hexadecimal pairs, with an optional prefix.

**Parameters:**
- `hex_color`: `str`
- `prefix`: `str` = `'#'`
- `pattern`: `str` = `'(?:[0-9a-fA-F]{2}){3,4}'`

**Returns:** `Self`

**Implementation Details:**
- Key calls: `cls.from_list`, `int`, `range`, `len`, `re.fullmatch`, `MalformedHexColor`, `hex_color.removeprefix`
- Raises: `MalformedHexColor` (If the supplied text is not hexadecimal color data.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (11 sites) (cross-pkg: 11, intra-pkg: 0, dynamic: 0, tests: 11)
- Cross-package callers: `cramph/src/cramph/data_types.py:36 (LifeCycleValue)`, `cramph/src/cramph/data_types.py:43 (LifeCycleValue)`, `cramph/src/cramph/data_types.py:49 (LifeCycleValue)`, `cramph/src/cramph/data_types.py:57 (LifeCycleValue)`, `cramph/src/cramph/data_types.py:62 (LifeCycleValue)`, `cramph/src/cramph/data_types.py:67 (LifeCycleValue)` (+5 more)
- Test references: `test/semantic_digital_twin_test/test_geometry/test_color.py:14 (test_a_hex_string_names_one_channel_per_pair_of_digits)`, `test/semantic_digital_twin_test/test_geometry/test_color.py:19 (test_a_hex_string_without_an_alpha_pair_is_fully_opaque)`, `test/semantic_digital_twin_test/test_geometry/test_color.py:23 (test_a_fourth_pair_of_digits_names_the_opacity)`, `test/semantic_digital_twin_test/test_geometry/test_color.py:27 (test_the_leading_hash_is_optional)`, `test/semantic_digital_twin_test/test_geometry/test_color.py:31 (test_a_hex_string_is_read_regardless_of_the_case_it_is_written_in)` (+6 more)

#### `Color.PINK`

- **Kind:** `classmethod` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L231-L235`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L231-L235) (5 LOC)

```python
@classmethod
def PINK(cls) -> Self
```

**Explanation:** Create an opaque pink color.

**Returns:** `Self` — Returns `cls.from_rgba(red=1, green=0, blue=1, opacity=1)`.

**Implementation Details:**
- Key calls: `cls.from_rgba`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Color.BLACK`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L238-L242`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L238-L242) (5 LOC)

```python
@classmethod
def BLACK(cls) -> Self
```

**Explanation:** Create an opaque black color.

**Returns:** `Self` — Returns `cls.from_rgba(red=0, green=0, blue=0, opacity=1)`.

**Implementation Details:**
- Key calls: `cls.from_rgba`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:2327 (KitchenEnvironment._build_environment_furniture)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:2075 (KitchenEnvironment._build_environment_furniture)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:1289 (KitchenEnvironment._build_environment_furniture)`

#### `Color.WHITE`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L245-L249`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L245-L249) (5 LOC)

```python
@classmethod
def WHITE(cls) -> Self
```

**Explanation:** Convenience factory classmethod returning an opaque white `Color` (`red=1, green=1, blue=1, opacity=1`) via `cls.from_rgba`. Frequently used as the default shape/material color.

**Contract (Docstring):** Create an opaque white color.

**Returns:** `Self`

**Implementation Details:**
- Key calls: `cls.from_rgba`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 18, dynamic: 0, tests: 0)
- Cross-package callers: `robokudo/src/robokudo/annotators/foundation_pose.py:417 (PoseVisualization.draw_bounding_box)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:2262 (KitchenEnvironment._build_environment_furniture)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:2238 (KitchenEnvironment._build_environment_furniture)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:2203 (KitchenEnvironment._build_environment_furniture)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:2138 (KitchenEnvironment._build_environment_furniture)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:2109 (KitchenEnvironment._build_environment_furniture)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:2032 (KitchenEnvironment._build_environment_furniture)` (+12 more)

#### `Color.RED`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L252-L256`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L252-L256) (5 LOC)

```python
@classmethod
def RED(cls) -> Self
```

**Explanation:** Convenience factory classmethod returning an opaque red `Color` (`red=1, green=0, blue=0, opacity=1`) via `cls.from_rgba`. Used in visual debugging, markers, and demos.

**Contract (Docstring):** Create an opaque red color.

**Returns:** `Self`

**Implementation Details:**
- Key calls: `cls.from_rgba`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 6)
- Cross-package callers: `robokudo/src/robokudo/annotators/open_vocabulary_object_detection_annotator.py:339 (OpenVocabularyObjectDetectionAnnotator.visualize_objects)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/building_floor.py:54 (SingleDoorRoom)`
- Test references: `test/conftest.py:1265 (kitchen_environment_fixture)`, `test/robokudo_test/test_open_vocabulary_object_detection_annotator.py:291 (test_visualize_objects_draws_roi_mask_without_mutating_source)`, `test/robokudo_test/test_ray_tracing_camera_interface.py:149 (test_interface_publishes_shared_rendered_frame)`, `test/semantic_digital_twin_test/test_geometry/test_color_hue_saturation_value.py:79 (test_rgb_and_hue_saturation_value_construction_share_equality_and_hash)`, `test/semantic_digital_twin_test/test_raytracer/test_camera_rendering.py:209 (test_body_color_assignments_preserve_bodies_sharing_a_color)` (+1 more)

#### `Color.GREEN`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L259-L263`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L259-L263) (5 LOC)

```python
@classmethod
def GREEN(cls) -> Self
```

**Explanation:** Convenience factory classmethod returning an opaque green `Color` (`red=0, green=1, blue=0, opacity=1`) via `cls.from_rgba`. Used in visual debugging, markers, and demos.

**Contract (Docstring):** Create an opaque green color.

**Returns:** `Self`

**Implementation Details:**
- Key calls: `cls.from_rgba`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 0, dynamic: 0, tests: 3)
- Cross-package callers: `robokudo/src/robokudo/annotators/foundation_pose.py:404 (PoseVisualization.draw_bounding_box)`, `robokudo/src/robokudo/annotators/open_vocabulary_object_detection_annotator.py:338 (OpenVocabularyObjectDetectionAnnotator.visualize_objects)`
- Test references: `test/conftest.py:1309 (kitchen_environment_fixture)`, `test/robokudo_test/test_open_vocabulary_object_detection_annotator.py:290 (test_visualize_objects_draws_roi_mask_without_mutating_source)`, `test/semantic_digital_twin_test/test_geometry/test_color_hue_saturation_value.py:47 (test_rgb_converts_to_normalized_hue_saturation_value)`

#### `Color.BLUE`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L266-L270`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L266-L270) (5 LOC)

```python
@classmethod
def BLUE(cls) -> Self
```

**Explanation:** Convenience factory classmethod returning an opaque blue `Color` (`red=0, green=0, blue=1, opacity=1`) via `cls.from_rgba`. Used in visual debugging, markers, and demos.

**Contract (Docstring):** Create an opaque blue color.

**Returns:** `Self`

**Implementation Details:**
- Key calls: `cls.from_rgba`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 4)
- Cross-package callers: `robokudo/src/robokudo/annotators/open_vocabulary_object_detection_annotator.py:337 (OpenVocabularyObjectDetectionAnnotator.visualize_objects)`
- Test references: `test/robokudo_test/test_open_vocabulary_object_detection_annotator.py:294 (test_visualize_objects_draws_roi_mask_without_mutating_source)`, `test/robokudo_test/test_open_vocabulary_object_detection_annotator.py:289 (test_visualize_objects_draws_roi_mask_without_mutating_source)`, `test/semantic_digital_twin_test/test_orm/test_rendered_frames.py:70 (test_rendered_frame_retains_body_color_assignments)`, `test/semantic_digital_twin_test/test_worlds/test_reasoning_queries.py:200 (test_filter_annotations_by_color)`

#### `Color.YELLOW`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L273-L277`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L273-L277) (5 LOC)

```python
@classmethod
def YELLOW(cls) -> Self
```

**Explanation:** Convenience factory classmethod returning an opaque yellow `Color` (`red=1, green=1, blue=0, opacity=1`) via `cls.from_rgba`. Used in visual debugging, markers, and demos.

**Contract (Docstring):** Create an opaque yellow color.

**Returns:** `Self`

**Implementation Details:**
- Key calls: `cls.from_rgba`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 3)
- Cross-package callers: `coraplex/demos/coraplex_tracy_montessori_demo/demo.py:123 (ShapeSortingPieceSet.shapes)`
- Test references: `test/conftest.py:1320 (kitchen_environment_fixture)`, `test/conftest.py:1287 (kitchen_environment_fixture)`, `test/semantic_digital_twin_test/test_worlds/test_reasoning_queries.py:211 (test_filter_annotations_by_color)`

#### `Color.CYAN`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L280-L284`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L280-L284) (5 LOC)

```python
@classmethod
def CYAN(cls) -> Self
```

**Explanation:** Convenience factory classmethod returning an opaque cyan `Color` (`red=0, green=1, blue=1, opacity=1`) via `cls.from_rgba`. Used in visual debugging, markers, and demos.

**Contract (Docstring):** Create an opaque cyan color.

**Returns:** `Self`

**Implementation Details:**
- Key calls: `cls.from_rgba`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 0, dynamic: 0, tests: 1)
- Cross-package callers: `coraplex/demos/coraplex_tracy_montessori_demo/demo.py:115 (ShapeSortingPieceSet.shapes)`, `coraplex/demos/coraplex_tracy_montessori_demo/demo.py:110 (ShapeSortingPieceSet.shapes)`, `robokudo/src/robokudo/annotators/open_vocabulary_object_detection_annotator.py:341 (OpenVocabularyObjectDetectionAnnotator.visualize_objects)`
- Test references: `test/robokudo_test/test_open_vocabulary_object_detection_annotator.py:293 (test_visualize_objects_draws_roi_mask_without_mutating_source)`

#### `Color.MAGENTA`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L287-L291`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L287-L291) (5 LOC)

```python
@classmethod
def MAGENTA(cls) -> Self
```

**Explanation:** Convenience factory classmethod returning an opaque magenta `Color` (`red=1, green=0, blue=1, opacity=1`) via `cls.from_rgba`. Used in visual debugging, markers, and demos.

**Contract (Docstring):** Create an opaque magenta color.

**Returns:** `Self`

**Implementation Details:**
- Key calls: `cls.from_rgba`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 1)
- Cross-package callers: `robokudo/src/robokudo/annotators/open_vocabulary_object_detection_annotator.py:340 (OpenVocabularyObjectDetectionAnnotator.visualize_objects)`
- Test references: `test/robokudo_test/test_open_vocabulary_object_detection_annotator.py:292 (test_visualize_objects_draws_roi_mask_without_mutating_source)`

#### `Color.GREY`

- **Kind:** `classmethod` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L294-L298`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L294-L298) (5 LOC)

```python
@classmethod
def GREY(cls) -> Self
```

**Explanation:** Create an opaque middle gray color.

**Returns:** `Self` — Returns `cls.from_rgba(red=0.5, green=0.5, blue=0.5, opacity=1)`.

**Implementation Details:**
- Key calls: `cls.from_rgba`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Color.GRAY`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L301-L305`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L301-L305) (5 LOC)

```python
@classmethod
def GRAY(cls) -> Self
```

**Explanation:** Create an opaque gray color.

**Returns:** `Self` — Returns `cls.from_rgba(red=0.498, green=0.498, blue=0.498, opacity=1)`.

**Implementation Details:**
- Key calls: `cls.from_rgba`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (27 sites) (cross-pkg: 0, intra-pkg: 27, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:2401 (KitchenEnvironment._build_environment_furniture)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:2257 (KitchenEnvironment._build_environment_furniture)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:2164 (KitchenEnvironment._build_environment_furniture)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:2056 (KitchenEnvironment._build_environment_furniture)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:1918 (KitchenEnvironment._build_environment_furniture)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:1867 (KitchenEnvironment._build_environment_furniture)` (+21 more)

#### `Color.BEIGE`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L308-L312`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L308-L312) (5 LOC)

```python
@classmethod
def BEIGE(cls) -> Self
```

**Explanation:** Create an opaque beige color.

**Returns:** `Self` — Returns `cls.from_rgba(red=1, green=0.827, blue=0.6078, opacity=1)`.

**Implementation Details:**
- Key calls: `cls.from_rgba`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (8 sites) (cross-pkg: 0, intra-pkg: 8, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:642 (KitchenSofa.create_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:2446 (KitchenEnvironment._build_environment_furniture)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:2425 (KitchenEnvironment._build_environment_furniture)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:2384 (KitchenEnvironment._build_environment_furniture)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:2367 (KitchenEnvironment._build_environment_furniture)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:2342 (KitchenEnvironment._build_environment_furniture)` (+2 more)

#### `Color.ORANGE`

- **Kind:** `classmethod` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L315-L319`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L315-L319) (5 LOC)

```python
@classmethod
def ORANGE(cls) -> Self
```

**Explanation:** Create an opaque orange color.

**Returns:** `Self` — Returns `cls.from_rgba(red=1, green=0.647, blue=0, opacity=1)`.

**Implementation Details:**
- Key calls: `cls.from_rgba`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (4 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Test references: `test/conftest.py:1298 (kitchen_environment_fixture)`, `test/conftest.py:1276 (kitchen_environment_fixture)`, `test/semantic_digital_twin_test/test_worlds/test_reasoning_queries.py:196 (test_filter_annotations_by_color)`, `test/semantic_digital_twin_test/test_worlds/test_reasoning_queries.py:204 (test_filter_annotations_by_color)`

### Class `Texture`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L323-L353`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L323-L353) | **Decorators:** `@dataclass` | **Class references:** 4 prod, 7 test

A 2D image texture applied to a geometric primitive's surface (for example a MuJoCo
box/cylinder/sphere geom's `material`).

Mesh shapes carry their own texture as part of their own trimesh visual instead, and
do not use this.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `file_path` | `str` | *(required)* | The texture image's file path. |
| `repeat` | `tuple[float, float]` | `(1.0, 1.0)` | How many times the texture tiles across the surface, along each of its two axes. |
| `uniform` | `bool` | `False` | Whether the texture is scaled uniformly across the surface, independent of the surface's own size, rather than scaled to fit it. |

#### `Texture.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L348-L353`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L348-L353) (6 LOC)

```python
def __post_init__(self)
```

**Explanation:** Normalize `repeat` to a tuple of floats so a texture stays equal to itself
across a serialization round-trip, which restores the pair as a list.

**Implementation Details:**
- Mutates state: `self.repeat`
- Key calls: `tuple`, `float`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `SurfaceFinish`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L356-L377`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L356-L377) | **Bases:** `StrEnum` | **Class references:** 2 prod, 2 test

How a surface reflects the light that falls on it.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MeshFileFormat`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L380-L410`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L380-L410) | **Bases:** `StrEnum` | **Class references:** 11 prod, 11 test

A file format meshes are stored in, named by its file extension.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `_MeshGeometry`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L414-L432`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L414-L432) | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

The geometry a `Mesh` is serialized as, in place of the file it reads.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `vertices` | `npt.NDArray[np.float64]` | *(required)* | The positions of the vertices, before the mesh's scale is applied. |
| `faces` | `npt.NDArray[np.int64]` | *(required)* | The vertex indices of each triangle. |
| `vertex_colors` | `npt.NDArray[np.uint8] \| None` | `None` | The RGBA colour of each vertex, or `None` for an uncoloured mesh. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `TrimeshMetadataKey`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L435-L444`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L435-L444) | **Bases:** `StrEnum` | **Class references:** 1 prod, 2 test

A key of the metadata trimesh attaches to a mesh it reads.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Scale`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L448-L546`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L448-L546) | **Decorators:** `@dataclass` | **Class references:** 50 prod, 50 test

Dataclass for storing the scale of geometric objects.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `x` | `float` | `1.0` | The scale in the x direction. |
| `y` | `float` | `1.0` | The scale in the y direction. |
| `z` | `float` | `1.0` | The scale in the z direction. |

#### `Scale.__hash__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L468-L469`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L468-L469) (2 LOC)

```python
def __hash__(self)
```

**Explanation:** Computes a hash from the `(self.x, self.y, self.z)` tuple so `Scale` instances can be stored in sets or used as dictionary keys.

**Implementation Details:**
- Key calls: `hash`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Scale.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L471-L477`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L471-L477) (7 LOC)

```python
def __post_init__(self)
```

**Explanation:** Make sure the scale values are floats, because ros2 sucks.

**Implementation Details:**
- Mutates state: `self.x`, `self.y`, `self.z`
- Key calls: `float`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Scale.to_simple_event`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L479-L497`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L479-L497) (19 LOC)

```python
def to_simple_event(self, extend_result_in_direction: Vector3 | None=None, amount: float=0.0) -> SimpleEvent
```

**Explanation:** Constructs a centered `random_events` `SimpleEvent` spanning `[-x/2, x/2] x [-y/2, y/2] x [-z/2, z/2]` along `SpatialVariables` `x`, `y`, and `z`. When `extend_result_in_direction` is provided, it delegates to `_extend_simple_event_in_direction` to expand the interval along that axis by `amount` (e.g., to model a container opening).

**Parameters:**
- `extend_result_in_direction`: `Vector3 | None` = `None`
- `amount`: `float` = `0.0`

**Returns:** `SimpleEvent`

**Implementation Details:**
- Key calls: `self._extend_simple_event_in_direction`, `SimpleEvent.from_data`, `closed`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 1, tests: 4)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:231 (ProcthorDoor._add_single_door_to_world)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:398 (HasRootBody.get_default_root_kinematic_structure_entity_specification)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:612 (HasRootRegion.get_default_root_kinematic_structure_entity_specification)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:1226 (HasCaseAsRootBody._create_container_event)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:1227 (HasCaseAsRootBody._create_container_event)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:365 (Aperture.get_default_root_kinematic_structure_entity_specification)`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:597 (TestFactories.test_calculate_supporting_surface)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:621 (TestFactories.test_supporting_surface_position_on_top_of_table)`, `test/semantic_digital_twin_test/test_specifications.py:444 (test_from_event_constructor_spawns)`, `test/semantic_digital_twin_test/test_specifications.py:461 (test_shape_constructors_apply_parent_T_self)`

#### `Scale._extend_simple_event_in_direction`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L499-L534`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L499-L534) (36 LOC)

```python
def _extend_simple_event_in_direction(self, simple_event: SimpleEvent, direction: Vector3, amount: float) -> SimpleEvent
```

**Explanation:** Mutates `simple_event` in place by extending the closed interval along the positive or negative unit axis matched by `direction.to_np().tolist()` (`±x`, `±y`, or `±z`) by `amount`. Used by `Scale.to_simple_event` when constructing container/opening spatial regions.

**Contract (Docstring):** Extend the inner event in the specified direction to create the container
opening in that direction.

**Parameters:**
- `simple_event`: `SimpleEvent`
- `direction`: `Vector3`
- `amount`: `float`

**Returns:** `SimpleEvent` — The modified inner event with the specified direction extended.

**Implementation Details:**
- Key calls: `direction.to_np().tolist`, `direction.to_np`, `closed`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:493 (Scale.to_simple_event)`

#### `Scale.to_bounding_box`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L536-L539`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L536-L539) (4 LOC)

```python
def to_bounding_box(self) -> VolumetricBoundingBox
```

**Explanation:** Builds a centered `VolumetricBoundingBox` with `min_point = (-x/2, -y/2, -z/2)`, `max_point = (x/2, y/2, z/2)`, and `origin=None` via `VolumetricBoundingBox.from_min_max`.

**Returns:** `VolumetricBoundingBox`

**Implementation Details:**
- Key calls: `VolumetricBoundingBox.from_min_max`, `Point3`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:838 (Floor.get_default_root_kinematic_structure_entity_specification)`

#### `Scale.to_np`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L541-L542`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L541-L542) (2 LOC)

```python
def to_np(self) -> np.ndarray
```

**Explanation:** Returns a 3-element NumPy array `[self.x, self.y, self.z]` representing the scale along each axis. Used when scaling `trimesh.Trimesh` objects and computing bounding dimensions.

**Returns:** `np.ndarray`

**Implementation Details:**
- Key calls: `np.array`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 3, dynamic: 62, tests: 469)
- Cross-package callers: `robokudo/src/robokudo/annotators/foundation_pose.py:374 (PoseVisualization.bounding_box)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:748 (Mesh.file_origin)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:912 (Mesh.scale_mesh)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:973 (Mesh.mesh)`
- Test references: `test/coraplex_test/conftest.py:101 (grasp_point_of)`, `test/coraplex_test/test_approach_sequence.py:111 (_fingers_at)`, `test/coraplex_test/test_approach_sequence.py:112 (_fingers_at)`, `test/coraplex_test/test_approach_sequence.py:243 (test_grasp_pose_is_the_middle_of_the_sequence)`, `test/coraplex_test/test_approach_sequence.py:242 (test_grasp_pose_is_the_middle_of_the_sequence)` (+464 more)

#### `Scale.xy`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L545-L546`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L545-L546) (2 LOC)

```python
@property
def xy(self) -> Scale
```

**Explanation:** Property returning a 2D planar projection `Scale(self.x, self.y, 0)` with the `z` component zeroed out.

**Returns:** `Scale`

**Implementation Details:**
- Key calls: `Scale`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/building_floor.py:81 (SingleDoorRoom.spawn)`

### Class `Shape`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L550-L706`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L550-L706) | **Bases:** `ABC`, `SubclassJSONSerializer`, `HasSimulatorProperties` | **Decorators:** `@dataclass` | **Class references:** 50 prod, 6 test

Base class for all shapes in the world.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `origin` | `HomogeneousTransformationMatrix` | `field(default_factory=HomogeneousTransformationMatrix)` |  |
| `color` | `Color` | `field(default_factory=Color)` |  |
| `texture` | `Texture \| None` | `None` | A texture applied to this shape's surface, or `None` for a flat `color`.  Only meaningful for primitive shapes (`Box`, `Cylinder`, `Sphere`); `Mesh` shapes carry their own texture as part of their trimesh visual instead. |
| `finish` | `SurfaceFinish \| None` | `None` | How this shape's surface takes light, or `None` where nobody has stated it.  > **Note:** `None` is deliberately distinct from `SurfaceFinish.MATTE`, so a     reader deciding how to look at the surface can tell a surface nobody described     from one described as matte. |

#### `Shape.volume`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L581-L588`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L581-L588) (8 LOC)

```python
@property
@abstractmethod
def volume(self) -> float
```

**Explanation:** Abstract property that subclasses implement to return the enclosed 3D volume of the shape in cubic meters. Primitives (`Box`, `Sphere`, `Cylinder`) compute exact analytic volumes rather than relying on polygonal mesh approximations.

**Contract (Docstring):** > **Note:** A primitive states the volume of the shape itself rather than of the
    mesh standing in for it, since a mesh only approximates a curved surface
    with a polygonal one and would report less than the shape holds.

**Returns:** `float` — The volume this shape encloses.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (5 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 6, tests: 0)
- Overridden by: `semantic_digital_twin.world_description.geometry.Mesh.volume`, `semantic_digital_twin.world_description.geometry.Sphere.volume`, `semantic_digital_twin.world_description.geometry.Cylinder.volume`, `semantic_digital_twin.world_description.geometry.Box.volume`
- Polymorphic/dynamic production references: `experiments/src/experiments/graph_of_convex_sets_experiments.py:436 (GraphOfConvexSetsFreespaceBenchmark.run)`, `experiments/src/experiments/graph_of_convex_sets_experiments.py:608 (GraphOfConvexSetsFreespaceBenchmark._region_volume)`, `robokudo/src/robokudo/types/annotation.py:365 (TSDFAnnotation.get_mesh)`, `robokudo/src/robokudo/types/annotation.py:371 (TSDFAnnotation.get_point_cloud)`, `robokudo/src/robokudo/types/annotation.py:377 (TSDFAnnotation.get_voxel_point_cloud)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:765 (Mesh.volume)`

#### `Shape.local_frame_bounding_box`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L592-L595`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L592-L595) (4 LOC)

```python
@property
@abstractmethod
def local_frame_bounding_box(self) -> VolumetricBoundingBox
```

**Explanation:** Abstract property that subclasses implement to return the axis-aligned `VolumetricBoundingBox` of the shape expressed in its own `origin` frame.

**Contract (Docstring):** Returns the bounding box of the shape.

**Returns:** `VolumetricBoundingBox`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 2, dynamic: 2, tests: 0)
- Overridden by: `semantic_digital_twin.world_description.geometry.Mesh.local_frame_bounding_box`, `semantic_digital_twin.world_description.geometry.Sphere.local_frame_bounding_box`, `semantic_digital_twin.world_description.geometry.Cylinder.local_frame_bounding_box`, `semantic_digital_twin.world_description.geometry.Box.local_frame_bounding_box`
- Cross-package callers: `experiments/src/experiments/free_space_volume_estimation.py:99 (ObstacleContainmentChecker.for_shape)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:698 (Shape.recenter_origin)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/polygons.py:279 (_shape_to_convex_set)`

#### `Shape.mesh`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L599-L604`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L599-L604) (6 LOC)

```python
@property
@abstractmethod
def mesh(self) -> trimesh.Trimesh
```

**Explanation:** The mesh object of the shape.

This should be implemented by subclasses.

**Returns:** `trimesh.Trimesh`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 8, tests: 8)
- Overridden by: `semantic_digital_twin.world_description.geometry.Mesh.mesh`, `semantic_digital_twin.world_description.geometry.Sphere.mesh`, `semantic_digital_twin.world_description.geometry.Cylinder.mesh`, `semantic_digital_twin.world_description.geometry.Box.mesh`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2965 (MujocoBuilder._build_shape)`, `semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:360 (ColoredShape._face_colors)`, `semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:365 (ColoredShape._face_colors)`, `semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:370 (ColoredShape._face_colors)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:614 (Shape.mesh_in_frame)`
- Test references: `test/semantic_digital_twin_test/test_collision_checking/test_giskard_bullet_wrapper.py:72 (scaled_non_convex_mesh)`, `test/semantic_digital_twin_test/test_collision_checking/test_giskard_bullet_wrapper.py:256 (DecomposerWatchingTheCache.apply_to_mesh_and_save)`, `test/semantic_digital_twin_test/test_collision_checking/test_giskard_bullet_wrapper.py:270 (test_a_decomposition_appears_in_the_cache_only_once_it_is_finished)`, `test/semantic_digital_twin_test/test_collision_checking/test_giskard_bullet_wrapper.py:318 (test_a_cached_copy_of_a_mesh_is_not_taken_for_its_decomposition)`, `test/semantic_digital_twin_test/test_collision_checking/test_giskard_bullet_wrapper.py:335 (test_a_cached_decomposition_is_not_taken_for_a_copy_of_the_mesh)` (+3 more)

#### `Shape.mesh_in_frame`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L606-L616`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L606-L616) (11 LOC)

```python
def mesh_in_frame(self, target_frame: KinematicStructureEntity) -> trimesh.Trimesh
```

**Explanation:** Returns a copy of `self.mesh` transformed from `self.origin` into `target_frame` using `world.transform(self.origin, target_frame).to_np()`. Resolves the owning world via `self.origin.reference_frame._world` and leaves `self.mesh` unmodified.

**Parameters:**
- `target_frame`: `KinematicStructureEntity` — The kinematic structure entity to express the mesh relative to.

**Returns:** `trimesh.Trimesh` — A copy of `mesh` transformed from this shape's own frame into *target_frame*.

**Implementation Details:**
- Key calls: `world_mesh.apply_transform`, `world.transform(self.origin, target_frame).to_np`, `world.transform`, `self.mesh.copy`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 2, tests: 2)
- Cross-package callers: `experiments/src/experiments/free_space_volume_estimation.py:102 (ObstacleContainmentChecker.for_shape)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/polygons.py:273 (_shape_to_convex_set)`
- Test references: `test/semantic_digital_twin_test/test_geometry/test_shape.py:563 (test_mesh_in_frame_applies_the_owning_bodys_world_transform)`, `test/semantic_digital_twin_test/test_geometry/test_shape.py:582 (test_mesh_in_frame_in_the_shapes_own_frame_matches_its_local_mesh)`

#### `Shape._serialized_fields`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L619-L623`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L619-L623) (5 LOC)

```python
@classmethod
def _serialized_fields(cls) -> list[Field]
```

**Explanation:** The fields a shape carries in its json: everything its constructor takes.

**Returns:** `list[Field]` — Returns `[field_ for field_ in fields(cls) if field_.init]`.

**Implementation Details:**
- Key calls: `fields`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.world_description.geometry.Mesh._serialized_fields`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:630 (Shape.to_json)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:639 (Shape._from_json)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:818 (Mesh._serialized_fields)`

#### `Shape.to_json`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L625-L632`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L625-L632) (8 LOC)

```python
def to_json(self, **kwargs) -> dict[str, Any]
```

**Explanation:** Serializes this instance into a JSON-compatible dictionary representation.

**Parameters:**
- `**kwargs` — Keyword arguments to hand on to the `to_json` calls for the values this object holds.

**Returns:** `dict[str, Any]` — The JSON dict

**Implementation Details:**
- Recursive implementation.
- Delegates partially to `super()`.
- Key calls: `super().to_json`, `super`, `to_json`, `getattr`, `self._serialized_fields`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer.to_json`
- Overridden by: `semantic_digital_twin.world_description.geometry.Mesh.to_json`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:830 (Mesh.to_json)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:851 (Mesh.to_json)`
- Test references: `test/semantic_digital_twin_test/test_geometry/test_shape.py:343 (test_textured_primitive_survives_serialization)`

#### `Shape._from_json`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L635-L642`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L635-L642) (8 LOC)

```python
@classmethod
def _from_json(cls, *, data: dict[str, Any], **kwargs) -> Self
```

**Explanation (Inherited from `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`):** Create an instance from a json dict.

This method is called from the from_json method after the correct subclass is
determined and should be overwritten by the subclass.

Deserializes and reconstructs an instance from a JSON dictionary payload.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON dict
- `**kwargs` — Additional keyword arguments to pass to the constructor of the subclass.

**Returns:** `Self` — The deserialized object

**Implementation Details:**
- Key calls: `cls`, `from_json`, `cls._serialized_fields`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`
- Overridden by: `semantic_digital_twin.world_description.geometry.Mesh._from_json`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:860 (Mesh._from_json)`

#### `Shape.__eq__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L644-L660`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L644-L660) (17 LOC)

```python
def __eq__(self, other: Shape) -> bool
```

**Explanation:** Two shapes are equal when their fields are, a field holding a transformation
when its matrix is equal in value, whatever frames it names.

**Parameters:**
- `other`: `Shape`

**Returns:** `bool`

**Implementation Details:**
- Key calls: `fields`, `getattr`, `isinstance`, `np.allclose`, `self_value.to_np`, `other_value.to_np`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Shape.copy_without_reference_frame`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L662-L675`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L662-L675) (14 LOC)

```python
def copy_without_reference_frame(self) -> Self
```

**Explanation:** Creates a copy of this shape without the reference frame.

**Returns:** `Self` — Returns `self.__class__(origin=new_origin, **new_props)`.

**Implementation Details:**
- Key calls: `self.__class__`, `deepcopy`, `getattr`, `fields`, `HomogeneousTransformationMatrix`, `self.origin.to_np`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 1)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py:146 (ShapeCollection.copy_without_reference_frame)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:289 (WorldEntityWithID.copy_for_world._resolve_item)`
- Test references: `test/semantic_digital_twin_test/test_collision_checking/test_giskard_bullet_wrapper.py:190 (test_create_shape_from_geometry_reuses_shape_for_repeated_geometry)`

#### `Shape.as_shape_collection`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L677-L688`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L677-L688) (12 LOC)

```python
def as_shape_collection(self) -> ShapeCollection
```

**Explanation:** Wraps this shape in a single-element shape collection anchored to its reference
frame.

**Returns:** `ShapeCollection` — Returns `ShapeCollection(shapes=[self], reference_frame=self.origin.reference_frame)`.

**Implementation Details:**
- Key calls: `ShapeCollection`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/specifications/kinematic_structure_entities.py:246 (KinematicStructureEntitySpecification.box)`, `semantic_digital_twin/src/semantic_digital_twin/specifications/kinematic_structure_entities.py:285 (KinematicStructureEntitySpecification.sphere)`, `semantic_digital_twin/src/semantic_digital_twin/specifications/kinematic_structure_entities.py:326 (KinematicStructureEntitySpecification.cylinder)`, `semantic_digital_twin/src/semantic_digital_twin/specifications/kinematic_structure_entities.py:369 (KinematicStructureEntitySpecification.mesh)`
- Test references: `test/semantic_digital_twin_test/test_specifications.py:571 (test_body_specification_distinct_visual_and_inertial)`

#### `Shape.recenter_origin`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L690-L706`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L690-L706) (17 LOC)

```python
def recenter_origin(self) -> None
```

**Explanation:** Moves the origin so the shape's local-frame bounding box is centered on it.

The translation is set to the negated bounding-box center while the origin's
existing rotation is preserved, leaving the shape's geometry symmetric about its
origin without re-orienting it.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.origin`
- Key calls: `HomogeneousTransformationMatrix.from_point_rotation_matrix`, `Point3`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/semantic_digital_twin_test/test_geometry/test_shape.py:66 (test_recenter_origin_centers_bounding_box)`, `test/semantic_digital_twin_test/test_geometry/test_shape.py:85 (test_recenter_origin_preserves_existing_rotation)`

### Class `Mesh`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L710-L1320`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L710-L1320) | **Bases:** `Shape` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 50 prod, 50 test

Abstract mesh class.

Subclasses must provide a `mesh` property returning a trimesh.Trimesh.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `scale` | `Scale` | `field(default_factory=Scale)` | Scale of the mesh. |
| `filename` | `str` | `''` | Filename of the mesh. |
| `file_T_mesh` | `HomogeneousTransformationMatrix` | `field(default_factory=HomogeneousTransformationMatrix)` | The mesh's own frame in the coordinates its file stores the vertices in; the vertices are taken relative to it before `scale` stretches them along its axes. MJCF describes it by a mesh's `refpos` and `refquat`. |

#### `Mesh.file_origin`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L737-L757`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L737-L757) (21 LOC)

```python
@property
def file_origin(self) -> HomogeneousTransformationMatrix
```

**Explanation:** Where to place the file's vertices, once `scale` stretched them along the
file's axes, for them to lie where this mesh lies, relative to the frame
`origin` is given in.

**Returns:** `HomogeneousTransformationMatrix` — Returns `HomogeneousTransformationMatrix(self.origin.to_np() @ mesh_T_scaled_file, reference_frame=self.origin.reference_frame)`.

**Implementation Details:**
- Key calls: `HomogeneousTransformationMatrix`, `self.origin.to_np`, `np.eye`, `np.allclose`, `MeshFileNotPlaceableByAPose`, `self.scale.to_np`, `self.file_T_mesh.to_np`
- Raises: `MeshFileNotPlaceableByAPose` (If the mesh is turned within its file and scaled unevenly.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py:226 (FileMeshToRos2Converter.convert)`
- Test references: `test/semantic_digital_twin_test/test_geometry/test_shape.py:885 (test_the_scaled_file_placed_at_its_file_origin_lies_where_the_mesh_does)`, `test/semantic_digital_twin_test/test_geometry/test_shape.py:900 (test_an_unevenly_scaled_mesh_turned_within_its_file_has_no_file_origin)`, `test/semantic_digital_twin_test/test_ros/test_ros2_msg_converter.py:483 (test_a_mesh_turned_within_its_file_is_drawn_from_its_file_origin)`

#### `Mesh.volume`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L760-L765`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L760-L765) (6 LOC)

```python
@property
def volume(self) -> float
```

**Explanation (Inherited from `semantic_digital_twin.world_description.geometry.Shape.volume`):** > **Note:** A primitive states the volume of the shape itself rather than of the
    mesh standing in for it, since a mesh only approximates a curved surface
    with a polygonal one and would report less than the shape holds.

Read-only property returning `self.mesh.volume`.

**Returns:** `float` — The volume the mesh's surface encloses, which is meaningful only for a watertight mesh.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 3)
- Overrides: `semantic_digital_twin.world_description.geometry.Shape.volume`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:648 (Body.has_collision)`
- Test references: `test/semantic_digital_twin_test/test_geometry/test_shape.py:312 (test_serialization_preserves_watertightness_of_a_closed_mesh)`, `test/semantic_digital_twin_test/test_geometry/test_shape.py:419 (test_cylinder_volume)`, `test/semantic_digital_twin_test/test_geometry/test_shape.py:427 (test_mesh_volume)`

#### `Mesh.local_frame_bounding_box`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L768-L774`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L768-L774) (7 LOC)

```python
@property
def local_frame_bounding_box(self) -> VolumetricBoundingBox
```

**Explanation:** Computes and returns the axis-aligned `VolumetricBoundingBox` of `self.mesh` relative to `self.origin` by calling `VolumetricBoundingBox.from_mesh(self.mesh, self.origin)`.

**Contract (Docstring):** Returns the local bounding box of the mesh.

The bounding box is axis-aligned and centered at the origin.

**Returns:** `VolumetricBoundingBox`

**Implementation Details:**
- Key calls: `VolumetricBoundingBox.from_mesh`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 0, dynamic: 2, tests: 1)
- Overrides: `semantic_digital_twin.world_description.geometry.Shape.local_frame_bounding_box`
- Cross-package callers: `robokudo/src/robokudo/annotators/foundation_pose.py:367 (PoseVisualization.bounding_box)`, `robokudo/src/robokudo/annotators/foundation_pose.py:1024 (FoundationPoseAnnotator.is_plausible_track)`, `robokudo/src/robokudo/world_descriptor.py:135 (BaseWorldDescriptor._center_mesh_origin)`
- Test references: `test/semantic_digital_twin_test/test_geometry/test_shape.py:57 (test_recenter_origin_centers_bounding_box)`

#### `Mesh._load_in_meters`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L777-L808`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L777-L808) (32 LOC)

```python
@staticmethod
def _load_in_meters(filename: str, process: bool=True) -> trimesh.Trimesh
```

**Explanation:** Loads a mesh file via `trimesh.load_scene(filename, process=process)`, taking a single identity-placed `Trimesh` directly to avoid double-copying and color conversion, or merging multi-node scenes via `scene.to_mesh()`. Strips raw PLY metadata (`TrimeshMetadataKey.RAW_PLY_FILE`) and converts units to `'meters'` when `mesh.units` is declared.

**Contract (Docstring):** Load a mesh file, converting its coordinates to meters when the file declares
the unit they are written in.

A file that declares no unit is read as it is written, because there is nothing to
convert from.

> **Note:** The scale a renderer applies on top of this must stay free of the
    conversion. RViz is handed the file itself and converts its units again.

**Parameters:**
- `filename`: `str` — The path of the mesh file.
- `process`: `bool` = `True` — Whether trimesh merges vertices and drops degenerate faces.

**Returns:** `trimesh.Trimesh` — The loaded mesh, measured in meters, without a copy of the raw file.

**Implementation Details:**
- Key calls: `mesh.convert_units`, `mesh.metadata.pop`, `len`, `np.allclose`, `np.eye`, `isinstance`, `scene.to_mesh`, `trimesh.load_scene`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:946 (Mesh.stored_mesh)`
- Test references: `test/semantic_digital_twin_test/test_collision_checking/test_giskard_bullet_wrapper.py:182 (test_create_shape_from_geometry_reuses_shape_for_repeated_geometry)`

#### `Mesh._serialized_fields`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L811-L820`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L811-L820) (10 LOC)

```python
@classmethod
def _serialized_fields(cls) -> list[Field]
```

**Explanation:** A mesh carries its package URI or its geometry, in its own frame, rather than the
file it was read from, which the process reading the json may not have.

**Returns:** `list[Field]` — Returns `[field_ for field_ in super()._serialized_fields() if field_.name not in ('filename', 'file_T_mesh')]`.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super()._serialized_fields`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.world_description.geometry.Shape._serialized_fields) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.world_description.geometry.Shape._serialized_fields`

#### `Mesh.to_json`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L822-L851`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L822-L851) (30 LOC)

```python
def to_json(self, **kwargs) -> dict[str, Any]
```

**Explanation:** Serializes a `Mesh` to JSON: if `self.package_uri` is present (a ROS package mesh), it emits `package_uri` and `file_T_mesh` without geometry bytes so readers resolve the file locally; otherwise it serializes `self.unscaled_mesh` as `_MeshGeometry` (vertices, faces, and vertex colors, baking `TextureVisuals` down to per-vertex colors via `to_color()` so color survives transport across ROS world synchronization).

**Contract (Docstring):** A mesh whose file lies in a ROS package is written as its `package_uri`
and without its geometry, which the reader resolves in its own install.

**Parameters:**
- `**kwargs` — Keyword arguments to hand on to the `to_json` calls for the values this object holds.

**Returns:** `dict[str, Any]` — The JSON dict

**Implementation Details:**
- Recursive implementation.
- Delegates partially to `super()`.
- Key calls: `super().to_json`, `super`, `to_json`, `_MeshGeometry`, `base_mesh.vertices.view`, `base_mesh.faces.view`, `np.asarray`, `isinstance`, `base_mesh.visual.to_color`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.world_description.geometry.Shape.to_json, krrood.adapters.json_serializer.SubclassJSONSerializer.to_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 11)
- Overrides: `semantic_digital_twin.world_description.geometry.Shape.to_json`, `krrood.adapters.json_serializer.SubclassJSONSerializer.to_json`
- Test references: `test/semantic_digital_twin_test/test_geometry/test_shape.py:123 (test_mesh_color_survives_serialization)`, `test/semantic_digital_twin_test/test_geometry/test_shape.py:256 (test_per_vertex_colors_survive_serialization_unwelded)`, `test/semantic_digital_twin_test/test_geometry/test_shape.py:286 (test_serialization_reproduces_the_same_mesh)`, `test/semantic_digital_twin_test/test_geometry/test_shape.py:309 (test_serialization_preserves_watertightness_of_a_closed_mesh)`, `test/semantic_digital_twin_test/test_geometry/test_shape.py:608 (test_a_shape_survives_a_json_round_trip)` (+6 more)

#### `Mesh._from_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L854-L877`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L854-L877) (24 LOC)

```python
@classmethod
def _from_json(cls, *, data: dict[str, Any], **kwargs: Any) -> Mesh
```

**Explanation:** Overrides `Shape._from_json` to read a mesh either from its package URI or
from its serialized geometry.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON dict
- `**kwargs`: `Any` — Additional keyword arguments to pass to the constructor of the subclass.

**Returns:** `Mesh` — The deserialized object

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `cls.from_trimesh`, `from_json`, `data.get`, `trimesh.Trimesh`, `super()._from_json`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.world_description.geometry.Shape._from_json, krrood.adapters.json_serializer.SubclassJSONSerializer._from_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.world_description.geometry.Shape._from_json`, `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`

#### `Mesh.add_uv`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L880-L893`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L880-L893) (14 LOC)

```python
@classmethod
def add_uv(cls, mesh: trimesh.Trimesh, uv: np.ndarray) -> trimesh.Trimesh
```

**Explanation:** Expands `mesh` so every face corner has its own unshared vertex (`F*3` vertices and sequential face triples) and attaches `TextureVisuals(uv=uv)` without vertex merging (`process=False`). Required because UV seams cannot share vertices across faces with different texture coordinates.

**Parameters:**
- `mesh`: `trimesh.Trimesh`
- `uv`: `np.ndarray`

**Returns:** `trimesh.Trimesh`

**Implementation Details:**
- Key calls: `TextureVisuals`, `trimesh.Trimesh`, `np.arange(len(vertices_new), dtype=np.int64).reshape`, `np.arange`, `len`, `faces.reshape`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1106 (Mesh.from_trimesh)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1320 (Mesh.project_texture_coordinates)`

#### `Mesh.add_texture`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L896-L902`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L896-L902) (7 LOC)

```python
@classmethod
def add_texture(cls, mesh: trimesh.Trimesh, texture_file_path: str) -> trimesh.Trimesh
```

**Explanation:** Opens the image at `texture_file_path` with PIL and assigns a `SimpleMaterial(name=material_name, image=image)` to `mesh.visual.material`, returning the updated `trimesh.Trimesh`.

**Parameters:**
- `mesh`: `trimesh.Trimesh`
- `texture_file_path`: `str`

**Returns:** `trimesh.Trimesh`

**Implementation Details:**
- Key calls: `SimpleMaterial`, `os.path.splitext`, `os.path.basename`, `Image.open`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1010 (Mesh.from_file)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1108 (Mesh.from_trimesh)`

#### `Mesh.scale_mesh`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L904-L913`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L904-L913) (10 LOC)

```python
def scale_mesh(self, scale: Scale) -> trimesh.Trimesh
```

**Explanation:** Scales the mesh according to the given scale.

**Parameters:**
- `scale`: `Scale` — The scale of the mesh.

**Returns:** `trimesh.Trimesh` — A scaled mesh object.

**Implementation Details:**
- Key calls: `copy_mesh.apply_scale`, `scale.to_np`, `deepcopy`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Mesh.local_file`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L916-L924`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L916-L924) (9 LOC)

```python
@property
def local_file(self) -> Path
```

**Explanation:** Resolves `self.filename` to a local filesystem `Path` via `MeshFileSources().resolve(self.filename)`. If the file is not locally present, a registered mesh source fetches and caches it alongside its material/texture files.

**Contract (Docstring):** The mesh's file on this machine.

A `filename` naming a file this machine does not hold is answered by
whichever registered source claims it, which copies it here first. The material
and texture files the mesh refers to by name sit beside the answer.

**Returns:** `Path`

**Implementation Details:**
- Key calls: `MeshFileSources().resolve`, `MeshFileSources`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 7, dynamic: 1, tests: 5)
- Cross-package callers: `robokudo/src/robokudo/annotators/foundation_pose.py:75 (ObjectClassMesh.estimator_mesh_file)`, `robokudo/src/robokudo/annotators/foundation_pose.py:81 (ObjectClassMesh.estimator_mesh_file)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:1725 (MujocoMeshConverter._post_convert)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py:220 (FileMeshToRos2Converter.mesh_resource_of)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py:294 (load_convex_mesh_shape)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py:292 (load_convex_mesh_shape)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:934 (Mesh.package_uri)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:946 (Mesh.stored_mesh)` (+1 more)
- Test references: `test/semantic_digital_twin_test/test_adapters/test_dataset_server.py:248 (TestMeshReadsThroughRegisteredSources.test_registered_source_answers_the_reference)`, `test/semantic_digital_twin_test/test_adapters/test_stl.py:65 (test_a_mesh_named_by_a_package_uri_is_read_from_that_package)`, `test/semantic_digital_twin_test/test_geometry/test_shape.py:686 (test_a_received_package_mesh_reads_the_file_of_the_receiving_install)`, `test/semantic_digital_twin_test/test_ros/test_visualization_marker.py:573 (test_a_mesh_rviz_loads_is_shown_as_it_is)`, `test/semantic_digital_twin_test/test_ros/test_visualization_marker.py:589 (test_a_mesh_whose_file_stores_too_many_vertices_for_16_bits_is_shown_as_it_is)`

#### `Mesh.package_uri`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L927-L938`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L927-L938) (12 LOC)

```python
@property
def package_uri(self) -> str | None
```

**Explanation:** The `package://` URI of the mesh's file, which every machine resolves in its
own install, or `None` when the file lies in no package's share directory.

**Returns:** `str | None`

**Implementation Details:**
- Key calls: `'/'.join`, `len`, `parts[::-1].index`, `self.filename.startswith`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py:218 (FileMeshToRos2Converter.mesh_resource_of)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:827 (Mesh.to_json)`

#### `Mesh.stored_mesh`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L941-L946`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L941-L946) (6 LOC)

```python
@property
def stored_mesh(self) -> trimesh.Trimesh
```

**Explanation:** The mesh with exactly the vertices and faces its file stores, before this
shape's scale is applied.

**Returns:** `trimesh.Trimesh` — Returns `self._load_in_meters(str(self.local_file), process=False)`.

**Implementation Details:**
- Key calls: `self._load_in_meters`, `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/viz_marker.py:97 (RvizLoadableMeshes._part_filenames)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:955 (Mesh.unscaled_mesh)`
- Test references: `test/semantic_digital_twin_test/test_geometry/test_shape.py:885 (test_the_scaled_file_placed_at_its_file_origin_lies_where_the_mesh_does)`

#### `Mesh.unscaled_mesh`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L949-L965`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L949-L965) (17 LOC)

```python
@property
def unscaled_mesh(self) -> trimesh.Trimesh
```

**Explanation:** The mesh `stored_mesh` describes, in the mesh's own frame
`file_T_mesh`, with its duplicate vertices welded unless it is coloured
per vertex, before this shape's scale is applied.

**Returns:** `trimesh.Trimesh` — Returns `mesh`.

**Implementation Details:**
- Key calls: `mesh.merge_vertices`, `mesh.apply_transform`, `np.linalg.inv`, `self.file_T_mesh.to_np`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 12)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py:360 (convert_to_obj_and_save_in_tmp)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:837 (Mesh.to_json)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:972 (Mesh.mesh)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_usd.py:224 (test_parse_keeps_a_top_level_prims_scale_in_its_shapes)`, `test/semantic_digital_twin_test/test_adapters/test_usd.py:304 (test_component_parser_keeps_a_components_scale_in_its_shapes)`, `test/semantic_digital_twin_test/test_adapters/test_usd.py:317 (test_component_parser_gives_geometry_outside_every_component_to_the_root)`, `test/semantic_digital_twin_test/test_adapters/test_usd.py:462 (test_component_parser_reads_the_geometry_of_an_instanceable_component)`, `test/semantic_digital_twin_test/test_adapters/test_usd.py:496 (test_create_mesh_shape_applies_a_non_uniform_scale)` (+7 more)

#### `Mesh.mesh`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L968-L981`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L968-L981) (14 LOC)

```python
@cached_property
def mesh(self) -> trimesh.Trimesh
```

**Explanation:** Cached property that builds the scaled and optionally colored `trimesh.Trimesh` from `self.unscaled_mesh` by applying `self.scale.to_np()`. It only overwrites `mesh.visual.vertex_colors` when `self.color != Color()` so native mesh materials or per-vertex colors from `.dae`/serialization are preserved by default.

**Contract (Docstring):** The mesh object.

**Returns:** `trimesh.Trimesh`

**Implementation Details:**
- Key calls: `Color`, `trimesh.visual.color.to_rgba`, `self.color.to_rgba`, `mesh.apply_scale`, `self.scale.to_np`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (9 sites) (cross-pkg: 9, intra-pkg: 13, dynamic: 13, tests: 47)
- Overrides: `semantic_digital_twin.world_description.geometry.Shape.mesh`
- Cross-package callers: `experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:113 (RelationalCircuitExperimentObject2D._mesh_centered_on_footprint)`, `robokudo/src/robokudo/annotators/foundation_pose.py:78 (ObjectClassMesh.estimator_mesh_file)`, `robokudo/src/robokudo/annotators/foundation_pose.py:81 (ObjectClassMesh.estimator_mesh_file)`, `robokudo/src/robokudo/annotators/foundation_pose.py:362 (PoseVisualization.bounding_box)`, `robokudo/src/robokudo/annotators/foundation_pose.py:383 (PoseVisualization.axes_pose)`, `robokudo/src/robokudo/annotators/foundation_pose.py:483 (PoseVisualization.posed_mesh)` (+3 more)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:1725 (MujocoMeshConverter._post_convert)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:1722 (MujocoMeshConverter._post_convert)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:1721 (MujocoMeshConverter._post_convert)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py:285 (load_convex_mesh_shape)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py:332 (convert_to_decomposed_obj_and_save_in_tmp)`, `semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py:609 (BoxDecomposer.apply_to_mesh)` (+7 more)
- Test references: `test/robokudo_test/test_foundation_pose.py:403 (test_mesh_file_declaring_its_unit_is_rewritten_in_meters)`, `test/robokudo_test/test_foundation_pose.py:929 (test_mesh_frame_bounding_box_spans_the_mesh)`, `test/robokudo_test/test_foundation_pose.py:949 (test_smallest_bounding_box_frame_uses_the_oriented_box)`, `test/semantic_digital_twin_test/test_adapters/test_dataset_server.py:156 (TestCopiedMeshLoads.test_reading_through_the_server_matches_reading_the_file)`, `test/semantic_digital_twin_test/test_adapters/test_dataset_server.py:157 (TestCopiedMeshLoads.test_reading_through_the_server_matches_reading_the_file)` (+42 more)

#### `Mesh.is_textured`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L984-L995`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L984-L995) (12 LOC)

```python
@cached_property
def is_textured(self) -> bool
```

**Explanation:** Whether the mesh's file paints its surface with a texture.

Answering it leaves `mesh` unloaded and the textures of the file's parts
unmerged.

**Returns:** `bool` — Returns `any((isinstance(part.visual, TextureVisuals) for part in file_scene.geometry.values()))`.

**Implementation Details:**
- Key calls: `any`, `isinstance`, `file_scene.geometry.values`, `trimesh.load_scene`, `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 4)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/semdt_to_ros2_converters.py:232 (FileMeshToRos2Converter.convert)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_urdf.py:169 (test_a_mesh_that_paints_itself_keeps_its_own_look)`, `test/semantic_digital_twin_test/test_geometry/test_shape.py:793 (test_a_file_painting_its_parts_with_textures_is_textured)`, `test/semantic_digital_twin_test/test_geometry/test_shape.py:800 (test_a_file_without_textures_is_not_textured)`, `test/semantic_digital_twin_test/test_geometry/test_shape.py:814 (test_telling_a_file_textured_does_not_merge_the_textures_of_its_parts)`

#### `Mesh.from_file`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L998-L1013`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L998-L1013) (16 LOC)

```python
@classmethod
def from_file(cls, file_path: str, texture_file_path: str | None=None, **kwargs) -> Mesh
```

**Explanation:** Factory classmethod that instantiates a `Mesh` from `file_path` (forwarding extra `kwargs`), and if `texture_file_path` is provided, attaches the texture image to `file_mesh.mesh` via `cls.add_texture`.

**Contract (Docstring):** Create a Mesh from a file path.

**Parameters:**
- `file_path`: `str` — Path to the mesh file.
- `texture_file_path`: `str | None` = `None` — Optional path to the texture file.
- `**kwargs`

**Returns:** `Mesh` — Mesh object.

**Implementation Details:**
- Key calls: `cls.add_texture`, `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 1, dynamic: 1, tests: 3)
- Cross-package callers: `coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py:418 (ShapeSortingBoard.body)`, `segmind/src/segmind/episode_segmenter.py:127 (EpisodeSceneLoader._load_stl)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py:585 (MJCFParser.parse_geom)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_mjcf.py:523 (test_parsing_a_scene_without_tendons_does_not_compile_it)`, `test/semantic_digital_twin_test/test_adapters/test_multi_sim.py:696 (test_a_parsed_geom_resolves_its_contacts_in_the_dimensions_it_declared)`, `test/semantic_digital_twin_test/test_geometry/test_mesh_file_storage.py:104 (test_file_supplied_mesh_is_not_removed)`

#### `Mesh.from_ply_file`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L1016-L1066`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L1016-L1066) (51 LOC)

```python
@classmethod
def from_ply_file(cls, ply_file_path: str, texture_file_path: str | None=None, origin: HomogeneousTransformationMatrix | None=None, scale: Scale | None=None) -> Mesh
```

**Explanation:** Reads a PLY file with `PlyData.read` and a texture image from `texture_file_path`, unpacks face-corner UV indices into unindexed per-corner vertices and UVs, constructs a textured `trimesh.Trimesh`, and exports it as an `OBJ` mesh via `Mesh.from_trimesh` for RViz2 compatibility.

**Contract (Docstring):** Create a Mesh from a PLY file path and an optional texture file path.

Ply files are not supported by RViz2, so we need to convert them to OBJ files
with the textures intact.

**Parameters:**
- `ply_file_path`: `str`
- `texture_file_path`: `str | None` = `None`
- `origin`: `HomogeneousTransformationMatrix | None` = `None`
- `scale`: `Scale | None` = `None`

**Returns:** `Mesh`

**Implementation Details:**
- Key calls: `Mesh.from_trimesh`, `trimesh.Trimesh`, `trimesh.visual.TextureVisuals`, `np.arange(len(vertices_unindexed)).reshape`, `np.arange`, `len`, `uv_per_corner.reshape`, `faces.reshape`, `np.stack`, `np.array` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 4)
- Cross-package callers: `experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:107 (RelationalCircuitExperimentObject2D._mesh_centered_on_footprint)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:448 (Sage10kObject.create_in_world)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_dataset_server.py:67 (served_dataset)`, `test/semantic_digital_twin_test/test_geometry/test_shape.py:93 (test_shape)`, `test/semantic_digital_twin_test/test_geometry/test_shape.py:153 (test_exported_mesh_gets_a_directory_of_its_own)`, `test/semantic_digital_twin_test/test_ros/test_ros2_msg_converter.py:361 (textured_chair)`

#### `Mesh.from_trimesh`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L1069-L1128`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L1069-L1128) (60 LOC)

```python
@classmethod
def from_trimesh(cls, mesh: trimesh.Trimesh, origin: HomogeneousTransformationMatrix | None=None, scale: Scale | None=None, uv: np.ndarray | None=None, texture_file_path: str | None=None, directory: Path | None=None, file_type: MeshFileFormat=MeshFileFormat.GLB, finish: SurfaceFinish | None=None) -> Mesh
```

**Explanation:** Exports an in-memory `trimesh.Trimesh` (optionally applying `uv` via `add_uv` and `texture_file_path` via `add_texture`) to a dedicated directory allocated by `MeshFileStorage` (or `directory` if given) in `file_type` format (default `GLB`), cleaning up the directory if export raises. Returns a `Mesh` pointing to the exported file path with the specified `origin`, `scale`, and `finish`.

**Contract (Docstring):** Create a Mesh by exporting a trimesh to a file.

The mesh is written into a directory of its own, so a material or texture written
beside it cannot collide with another export's.

> **Warning:** Without an explicit directory the file lives only as long as this
    process. Such a path must not be stored in anything that outlives it.

**Parameters:**
- `mesh`: `trimesh.Trimesh` — The mesh to export.
- `origin`: `HomogeneousTransformationMatrix | None` = `None` — Origin of the mesh.
- `scale`: `Scale | None` = `None` — Scale of the mesh.
- `uv`: `np.ndarray | None` = `None` — UV coordinates to apply before exporting.
- `texture_file_path`: `str | None` = `None` — Path of a texture to apply before exporting.
- `directory`: `Path | None` = `None` — Where to place the mesh's own directory inside of /tmp, defaulting to a root that is removed when this process exits.
- `file_type`: `MeshFileFormat` = `MeshFileFormat.GLB` — Format to export the mesh in.
- `finish`: `SurfaceFinish | None` = `None` — How the exported mesh's surface takes light.

**Returns:** `Mesh` — Mesh reading from the exported file.

**Implementation Details:**
- Key calls: `cls`, `str`, `mesh.export`, `shutil.rmtree`, `MeshFileStorage().allocate_directory`, `MeshFileStorage`, `MeshFileStorage.create_mesh_directory`, `Path`, `cls.add_texture`, `cls.add_uv` (+3 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 22, dynamic: 0, tests: 47)
- Cross-package callers: `robokudo/src/robokudo/annotators/foundation_pose.py:81 (ObjectClassMesh.estimator_mesh_file)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/fbx.py:198 (FBXParser.create_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/schema.py:394 (GraspClutter6DScene._create_object_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py:535 (MJCFParser.parse_geom)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/viz_marker.py:106 (RvizLoadableMeshes._part_filenames)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:339 (Sage10kWall.create_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:653 (Sage10kDoor.create_in_world)` (+16 more)
- Test references: `test/experiments_test/test_free_space_volume_estimation.py:87 (test_non_watertight_mesh_is_convex_decomposed_instead_of_using_its_bounding_box)`, `test/experiments_test/test_free_space_volume_estimation.py:121 (test_decomposition_yielding_no_pieces_falls_back_to_the_bounding_box)`, `test/semantic_digital_twin_test/test_adapters/test_multi_sim.py:1899 (_textured_tetrahedron_as_glb)`, `test/semantic_digital_twin_test/test_adapters/test_multi_sim.py:1910 (test_meshes_written_as_glb_compile)`, `test/semantic_digital_twin_test/test_collision_checking/test_flat_mesh_decomposition.py:25 (test_world_builds_collision_object_for_flat_mesh)` (+42 more)

#### `Mesh.box`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L1131-L1149`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L1131-L1149) (19 LOC)

```python
@classmethod
def box(cls, extents: tuple[float, float, float]=(1.0, 1.0, 1.0), origin: HomogeneousTransformationMatrix | None=None, scale: Scale | None=None) -> Mesh
```

**Explanation:** Create a box-shaped Mesh.

**Parameters:**
- `extents`: `tuple[float, float, float]` = `(1.0, 1.0, 1.0)` — Side lengths of the box along x, y, z.
- `origin`: `HomogeneousTransformationMatrix | None` = `None` — Origin of the mesh.
- `scale`: `Scale | None` = `None` — Scale of the mesh.

**Returns:** `Mesh` — Mesh wrapping a box trimesh.

**Implementation Details:**
- Key calls: `cls.from_trimesh`, `trimesh.creation.box`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (4 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 62)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/pipeline/mesh_decomposition/box_decomposer.py:660 (BoxDecomposer.apply_to_mesh_and_save)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:607 (KitchenSofa.create_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:611 (KitchenSofa.create_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1435 (Box.mesh)`
- Test references: `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:170 (_cache_off_center_mesh)`, `test/robokudo_test/test_foundation_pose.py:282 (box_mesh_file)`, `test/robokudo_test/test_foundation_pose.py:393 (test_mesh_file_declaring_its_unit_is_rewritten_in_meters)`, `test/robokudo_test/test_foundation_pose.py:418 (test_multi_part_mesh_is_rewritten_as_one_mesh)`, `test/robokudo_test/test_foundation_pose.py:417 (test_multi_part_mesh_is_rewritten_as_one_mesh)` (+57 more)

#### `Mesh.triangular_prism`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L1152-L1178`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L1152-L1178) (27 LOC)

```python
@classmethod
def triangular_prism(cls, side: float, height: float, origin: HomogeneousTransformationMatrix | None=None) -> Mesh
```

**Explanation:** Factory classmethod that generates an upright equilateral triangular prism of edge length `side` and height `height` (apex along `+x`) using `trimesh.creation.extrude_triangulation`, centered on the midpoint of its bounding box rather than its centroid, and exports it via `cls.from_trimesh`.

**Contract (Docstring):** Create an upright prism of equilateral cross-section, its apex pointing along +x.

The prism is centred on the middle of its bounding box rather than on its
centroid, so its flat face and its apex stand equally far from its origin.

**Parameters:**
- `side`: `float` — Side of the triangular cross-section.
- `height`: `float` — Height of the prism along z.
- `origin`: `HomogeneousTransformationMatrix | None` = `None` — Origin of the mesh.

**Returns:** `Mesh` — Mesh wrapping the prism.

**Implementation Details:**
- Key calls: `cls.from_trimesh`, `solid.apply_translation`, `trimesh.creation.extrude_triangulation`, `np.array`, `math.sqrt`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 3)
- Cross-package callers: `coraplex/demos/coraplex_tracy_montessori_demo/demo.py:125 (ShapeSortingPieceSet.shapes)`
- Test references: `test/semantic_digital_twin_test/test_geometry/test_shape.py:728 (test_a_triangular_prism_has_the_side_and_height_it_is_built_with)`, `test/semantic_digital_twin_test/test_geometry/test_shape.py:747 (test_a_triangular_prism_is_centred_on_its_bounding_box)`, `test/semantic_digital_twin_test/test_geometry/test_shape.py:756 (test_a_triangular_prism_points_its_apex_along_x)`

#### `Mesh.from_vertices_and_faces`

- **Kind:** `classmethod` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L1181-L1207`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L1181-L1207) (27 LOC)

```python
@classmethod
def from_vertices_and_faces(cls, vertices: np.ndarray, faces: np.ndarray, origin: np.ndarray, scale: np.ndarray, uv: np.ndarray | None=None, texture_file_path: str | None=None) -> Mesh
```

**Explanation:** Convenience factory classmethod that constructs a `trimesh.Trimesh` from raw `vertices` and `faces` arrays and exports it via `cls.from_trimesh` with optional `uv` and `texture_file_path`. Currently unreferenced in production code.

**Contract (Docstring):** Create a mesh from vertices, faces, origin, and scale.

**Parameters:**
- `vertices`: `np.ndarray` — Vertices of the mesh.
- `faces`: `np.ndarray` — Faces of the mesh.
- `origin`: `np.ndarray` — Origin of the mesh.
- `scale`: `np.ndarray` — Scale of the mesh.
- `uv`: `np.ndarray | None` = `None` — Optional UV coordinates.
- `texture_file_path`: `str | None` = `None`

**Returns:** `Mesh` — Mesh object.

**Implementation Details:**
- Key calls: `cls.from_trimesh`, `trimesh.Trimesh`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Mesh.from_3d_points`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L1210-L1285`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L1210-L1285) (76 LOC)

```python
@classmethod
def from_3d_points(cls, points_3d: list[Point3], reference_frame: KinematicStructureEntity | None=None, minimum_thickness: float=0.005, singular_value_ratio_tolerance: float=1e-07) -> Self
```

**Explanation:** Constructs a 3D convex-hull `Mesh` from `points_3d` by deduplicating points, computing principal axes via SVD on centered coordinates, and checking whether the point cloud is thinner than `minimum_thickness` or near-planar (singular value ratio below `singular_value_ratio_tolerance`). If near-planar, it duplicates points shifted `±minimum_thickness / 2` along the normal axis to guarantee a valid 3D volume before computing `trimesh.points.PointCloud(...).convex_hull` and exporting via `cls.from_trimesh`.

**Contract (Docstring):** Constructs a Region from a list of 3D points by creating a convex hull around
them. The points are analyzed to determine if they are approximately planar. If
they are, a minimum thickness is added to ensure the region has a non-zero
volume.

**Parameters:**
- `points_3d`: `list[Point3]` — List of 3D points.
- `reference_frame`: `KinematicStructureEntity | None` = `None` — Optional reference frame.
- `minimum_thickness`: `float` = `0.005` — Minimum thickness to add if points are near-planar.
- `singular_value_ratio_tolerance`: `float` = `1e-07` — Tolerance for determining planarity based on singular value ratio.

**Returns:** `Self` — Region object.

**Implementation Details:**
- Key calls: `cls.from_trimesh`, `HomogeneousTransformationMatrix`, `hull.process`, `hull.update_faces`, `hull.nondegenerate_faces`, `hull.remove_unreferenced_vertices`, `trimesh.points.PointCloud`, `np.vstack`, `np.ptp`, `np.linalg.norm` (+7 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/specifications/kinematic_structure_entities.py:451 (KinematicStructureEntitySpecification.from_3d_points)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:520 (KinematicStructureEntity.from_3d_points)`
- Test references: `test/semantic_digital_twin_test/test_geometry/test_shape.py:49 (test_recenter_origin_centers_bounding_box)`, `test/semantic_digital_twin_test/test_geometry/test_shape.py:74 (test_recenter_origin_preserves_existing_rotation)`

#### `Mesh.project_texture_coordinates`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L1288-L1320`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L1288-L1320) (33 LOC)

```python
@classmethod
def project_texture_coordinates(cls, mesh: trimesh.Trimesh, projection_axis: np.ndarray, scale: np.ndarray) -> trimesh.Trimesh
```

**Explanation:** Generates planar UV coordinates for `mesh` by expanding face-corner vertices, selecting the two axes orthogonal to `projection_axis`, normalizing vertex coordinates by `scale` shifted by `+0.5`, and attaching them via `cls.add_uv`.

**Contract (Docstring):** Generate texture coordinates by projecting vertices along an axis and normalizing by scale.
This prepares the mesh for rendering with a texture map using
`UV mapping <https://en.wikipedia.org/wiki/UV_mapping>`_.

**Parameters:**
- `mesh`: `trimesh.Trimesh` — The mesh to apply UVs to.
- `projection_axis`: `np.ndarray` — A (3,) array representing the axis to project along (e.g., [0, 0, 1] for Z).
- `scale`: `np.ndarray` — A (3,) array for normalizing the UV coordinates (e.g., dimensions of the box).

**Returns:** `trimesh.Trimesh` — A new mesh with UV coordinates and expanded vertices.

**Implementation Details:**
- Key calls: `cls.add_uv`, `np.zeros`, `len`, `np.where`, `mesh.faces.reshape`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:329 (Sage10kWall.create_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:645 (Sage10kDoor.create_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:802 (Sage10kRoom._create_floor)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:878 (Sage10kRoom.create_in_world)`

### Class `Sphere`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L1324-L1360`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L1324-L1360) | **Bases:** `Shape` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 36 prod, 50 test

A sphere shape.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `radius` | `float` | `0.5` | Radius of the sphere. |

#### `Sphere.volume`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L1335-L1336`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L1335-L1336) (2 LOC)

```python
@property
def volume(self) -> float
```

**Explanation:** Returns the exact analytic volume of the sphere: `(4.0 / 3.0) * math.pi * self.radius**3`.

**Inherited Contract (`semantic_digital_twin.world_description.geometry.Shape.volume`):** > **Note:** A primitive states the volume of the shape itself rather than of the
    mesh standing in for it, since a mesh only approximates a curved surface
    with a polygonal one and would report less than the shape holds.

**Returns:** `float` — The volume this shape encloses.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (4 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 5, tests: 4)
- Overrides: `semantic_digital_twin.world_description.geometry.Shape.volume`
- Polymorphic/dynamic production references: `experiments/src/experiments/random_events_experiments/curved_region_approximation.py:197 (CoveringApproximation.intersection_over_union)`, `robokudo/src/robokudo/types/annotation.py:365 (TSDFAnnotation.get_mesh)`, `robokudo/src/robokudo/types/annotation.py:371 (TSDFAnnotation.get_point_cloud)`, `robokudo/src/robokudo/types/annotation.py:377 (TSDFAnnotation.get_voxel_point_cloud)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:765 (Mesh.volume)`
- Test references: `test/experiments_test/test_curved_region_approximation.py:149 (test_representation_never_claims_more_than_it_covers)`, `test/semantic_digital_twin_test/test_geometry/test_shape.py:312 (test_serialization_preserves_watertightness_of_a_closed_mesh)`, `test/semantic_digital_twin_test/test_geometry/test_shape.py:408 (test_sphere_volume)`, `test/semantic_digital_twin_test/test_geometry/test_shape.py:419 (test_cylinder_volume)`

#### `Sphere.mesh`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L1339-L1345`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L1339-L1345) (7 LOC)

```python
@property
def mesh(self) -> trimesh.Trimesh
```

**Explanation:** Returns a trimesh object representing the sphere.

**Returns:** `trimesh.Trimesh` — Returns `mesh`.

**Implementation Details:**
- Key calls: `trimesh.visual.color.to_rgba`, `self.color.to_rgba`, `trimesh.creation.icosphere`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 14)
- Overrides: `semantic_digital_twin.world_description.geometry.Shape.mesh`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1011 (Mesh.from_file)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1010 (Mesh.from_file)`
- Test references: `test/semantic_digital_twin_test/test_geometry/test_shape.py:126 (test_mesh_color_survives_serialization)`, `test/semantic_digital_twin_test/test_geometry/test_shape.py:259 (test_per_vertex_colors_survive_serialization_unwelded)`, `test/semantic_digital_twin_test/test_geometry/test_shape.py:289 (test_serialization_reproduces_the_same_mesh)`, `test/semantic_digital_twin_test/test_geometry/test_shape.py:294 (test_serialization_reproduces_the_same_mesh)`, `test/semantic_digital_twin_test/test_geometry/test_shape.py:296 (test_serialization_reproduces_the_same_mesh)` (+9 more)

#### `Sphere.local_frame_bounding_box`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L1348-L1360`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L1348-L1360) (13 LOC)

```python
@property
def local_frame_bounding_box(self) -> VolumetricBoundingBox
```

**Explanation:** Returns the bounding box of the sphere.

**Returns:** `VolumetricBoundingBox` — Returns `VolumetricBoundingBox(-self.radius, -self.radius, -self.radius, self.radius, self.radius, self.radius, self.origin)`.

**Implementation Details:**
- Key calls: `VolumetricBoundingBox`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.world_description.geometry.Shape.local_frame_bounding_box) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.world_description.geometry.Shape.local_frame_bounding_box`

### Class `Cylinder`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L1364-L1411`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L1364-L1411) | **Bases:** `Shape` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 41 prod, 50 test

A cylinder shape.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `width` | `float` | `0.5` |  |
| `height` | `float` | `0.5` |  |

#### `Cylinder.radius`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L1373-L1377`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L1373-L1377) (5 LOC)

```python
@property
def radius(self) -> float
```

**Explanation:** Returns the cylinder's circular cross-section radius as `self.width / 2.0`.

**Returns:** `float` — Radius of the circle the cylinder's width spans.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 3, dynamic: 32, tests: 7)
- Cross-package callers: `experiments/src/experiments/random_events_experiments/curved_region_approximation.py:103 (EuclideanDisc.covering_boxes)`, `experiments/src/experiments/random_events_experiments/curved_region_approximation.py:102 (EuclideanDisc.covering_boxes)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:1695 (MujocoCylinderConverter._post_convert)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1381 (Cylinder.volume)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1389 (Cylinder.mesh)`
- Test references: `test/robokudo_test/test_cas_annotation_codecs.py:131 (test_sphere_annotation_serialization_roundtrip_preserves_radius)`, `test/robokudo_test/test_utils_annotation_conversion.py:441 (TestUtilsAnnotationConversion.test_bounding_box_3d_for_shape_size_converter_convert)`, `test/robokudo_test/test_utils_annotation_conversion.py:516 (TestUtilsAnnotationConversion.test_sphere_2_od_converter_convert)`, `test/semantic_digital_twin_test/test_adapters/test_gazebo.py:208 (TestSingleModelParsing.test_parses_shape_dimensions)`, `test/semantic_digital_twin_test/test_adapters/test_multi_sim.py:613 (test_builder_sizes_a_cylinder_by_its_radius_and_half_its_height)` (+2 more)

#### `Cylinder.volume`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L1380-L1381`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L1380-L1381) (2 LOC)

```python
@property
def volume(self) -> float
```

**Explanation:** Returns the exact analytic volume of the cylinder: `math.pi * self.radius**2 * self.height`.

**Inherited Contract (`semantic_digital_twin.world_description.geometry.Shape.volume`):** > **Note:** A primitive states the volume of the shape itself rather than of the
    mesh standing in for it, since a mesh only approximates a curved surface
    with a polygonal one and would report less than the shape holds.

**Returns:** `float` — The volume this shape encloses.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (4 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 5, tests: 3)
- Overrides: `semantic_digital_twin.world_description.geometry.Shape.volume`
- Polymorphic/dynamic production references: `experiments/src/experiments/random_events_experiments/curved_region_approximation.py:197 (CoveringApproximation.intersection_over_union)`, `robokudo/src/robokudo/types/annotation.py:365 (TSDFAnnotation.get_mesh)`, `robokudo/src/robokudo/types/annotation.py:371 (TSDFAnnotation.get_point_cloud)`, `robokudo/src/robokudo/types/annotation.py:377 (TSDFAnnotation.get_voxel_point_cloud)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:765 (Mesh.volume)`
- Test references: `test/semantic_digital_twin_test/test_geometry/test_shape.py:312 (test_serialization_preserves_watertightness_of_a_closed_mesh)`, `test/semantic_digital_twin_test/test_geometry/test_shape.py:418 (test_cylinder_volume)`, `test/semantic_digital_twin_test/test_geometry/test_shape.py:419 (test_cylinder_volume)`

#### `Cylinder.mesh`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L1384-L1392`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L1384-L1392) (9 LOC)

```python
@property
def mesh(self) -> trimesh.Trimesh
```

**Explanation:** Returns a trimesh object representing the cylinder.

**Returns:** `trimesh.Trimesh` — Returns `mesh`.

**Implementation Details:**
- Key calls: `trimesh.visual.color.to_rgba`, `self.color.to_rgba`, `trimesh.creation.cylinder`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 15)
- Overrides: `semantic_digital_twin.world_description.geometry.Shape.mesh`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1011 (Mesh.from_file)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1010 (Mesh.from_file)`
- Test references: `test/semantic_digital_twin_test/test_geometry/test_shape.py:126 (test_mesh_color_survives_serialization)`, `test/semantic_digital_twin_test/test_geometry/test_shape.py:259 (test_per_vertex_colors_survive_serialization_unwelded)`, `test/semantic_digital_twin_test/test_geometry/test_shape.py:289 (test_serialization_reproduces_the_same_mesh)`, `test/semantic_digital_twin_test/test_geometry/test_shape.py:294 (test_serialization_reproduces_the_same_mesh)`, `test/semantic_digital_twin_test/test_geometry/test_shape.py:296 (test_serialization_reproduces_the_same_mesh)` (+10 more)

#### `Cylinder.local_frame_bounding_box`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L1395-L1411`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L1395-L1411) (17 LOC)

```python
@property
def local_frame_bounding_box(self) -> VolumetricBoundingBox
```

**Explanation:** Returns the axis-aligned `VolumetricBoundingBox` centered at `self.origin` spanning `[-width/2, width/2]` in `x` and `y` and `[-height/2, height/2]` in `z`.

**Contract (Docstring):** Returns the bounding box of the cylinder.

The bounding box is axis-aligned and centered at the origin.

**Returns:** `VolumetricBoundingBox`

**Implementation Details:**
- Key calls: `VolumetricBoundingBox`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.world_description.geometry.Shape.local_frame_bounding_box`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/world_descriptor.py:163 (BaseWorldDescriptor.build_objects)`

### Class `Box`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L1415-L1457`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L1415-L1457) | **Bases:** `Shape` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 50 prod, 50 test

A box shape.

Pivot point is at the center of the box.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `scale` | `Scale` | `field(default_factory=Scale)` |  |

#### `Box.volume`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L1425-L1426`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L1425-L1426) (2 LOC)

```python
@property
def volume(self) -> float
```

**Explanation:** Returns the exact analytic volume of the box: `self.scale.x * self.scale.y * self.scale.z`.

**Inherited Contract (`semantic_digital_twin.world_description.geometry.Shape.volume`):** > **Note:** A primitive states the volume of the shape itself rather than of the
    mesh standing in for it, since a mesh only approximates a curved surface
    with a polygonal one and would report less than the shape holds.

**Returns:** `float` — The volume this shape encloses.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 5)
- Overrides: `semantic_digital_twin.world_description.geometry.Shape.volume`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/types/annotation.py:365 (TSDFAnnotation.get_mesh)`, `robokudo/src/robokudo/types/annotation.py:371 (TSDFAnnotation.get_point_cloud)`, `robokudo/src/robokudo/types/annotation.py:377 (TSDFAnnotation.get_voxel_point_cloud)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:765 (Mesh.volume)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_json_parsing.py:423 (test_json_serialization_with_mesh)`, `test/semantic_digital_twin_test/test_geometry/test_shape.py:312 (test_serialization_preserves_watertightness_of_a_closed_mesh)`, `test/semantic_digital_twin_test/test_geometry/test_shape.py:404 (test_box_volume)`, `test/semantic_digital_twin_test/test_geometry/test_shape.py:419 (test_cylinder_volume)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:1257 (test_flat_shape_is_recognised_by_its_surface)`

#### `Box.mesh`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L1429-L1437`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L1429-L1437) (9 LOC)

```python
@property
def mesh(self) -> trimesh.Trimesh
```

**Explanation:** Returns a trimesh object representing the box.

The box is centered at the origin and has the specified scale.

**Returns:** `trimesh.Trimesh` — Returns `mesh`.

**Implementation Details:**
- Key calls: `trimesh.visual.color.to_rgba`, `self.color.to_rgba`, `trimesh.creation.box`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 2, tests: 18)
- Overrides: `semantic_digital_twin.world_description.geometry.Shape.mesh`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:798 (Sage10kRoom._create_floor)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:692 (PlaceIsOccupied.__call__)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_json_parsing.py:423 (test_json_serialization_with_mesh)`, `test/semantic_digital_twin_test/test_adapters/test_json_parsing.py:417 (test_json_serialization_with_mesh)`, `test/semantic_digital_twin_test/test_geometry/test_shape.py:126 (test_mesh_color_survives_serialization)`, `test/semantic_digital_twin_test/test_geometry/test_shape.py:259 (test_per_vertex_colors_survive_serialization_unwelded)`, `test/semantic_digital_twin_test/test_geometry/test_shape.py:289 (test_serialization_reproduces_the_same_mesh)` (+13 more)

#### `Box.local_frame_bounding_box`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L1440-L1457`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L1440-L1457) (18 LOC)

```python
@property
def local_frame_bounding_box(self) -> VolumetricBoundingBox
```

**Explanation:** Returns the axis-aligned `VolumetricBoundingBox` centered at `self.origin` spanning `[-scale.x/2, scale.x/2]`, `[-scale.y/2, scale.y/2]`, and `[-scale.z/2, scale.z/2]`.

**Contract (Docstring):** Returns the local bounding box of the box.

The bounding box is axis-aligned and centered at the origin.

**Returns:** `VolumetricBoundingBox`

**Implementation Details:**
- Key calls: `VolumetricBoundingBox`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.world_description.geometry.Shape.local_frame_bounding_box`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/world_descriptor.py:163 (BaseWorldDescriptor.build_objects)`

### Class `CoordinateBounds`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L1461-L1503`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L1461-L1503) | **Bases:** `Bounds[npt.NDArray[np.float64]]` | **Decorators:** `@dataclass` | **Class references:** 6 prod, 4 test

Bounds whose corners are plain coordinate vectors, one coordinate per axis.

#### `CoordinateBounds.clip_segment`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L1466-L1503`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L1466-L1503) (38 LOC)

```python
def clip_segment(self, start: npt.NDArray[np.float64], direction: npt.NDArray[np.float64]) -> SimpleInterval | None
```

**Explanation:** Clips the parametrized line segment `start + t * direction` (`t` in `[0, 1]`) against the axis-aligned bounds using the slab intersection algorithm over raw NumPy arrays (avoiding CasADi symbolic overhead in inner loops). Returns a closed `SimpleInterval` of `[t_min, t_max]` inside the box, or `None` if the segment misses or lies parallel outside any slab.

**Contract (Docstring):** Clip the parametrized segment `start + t * direction` (`t` in `[0, 1]`)
against this region, using the slab method.

> **Note:**
    `start`/`direction` are plain arrays rather than `Point3`/
    `Vector3` on purpose: this runs once per graph node on every
    collision check, and `Point3`/`Vector3` arithmetic pays a
    symbolic (casadi) cost on every access. Callers should convert to arrays
    once before looping, not per call.

**Parameters:**
- `start`: `npt.NDArray[np.float64]` — The segment's start point.
- `direction`: `npt.NDArray[np.float64]` — The vector from the segment's start to its end.

**Returns:** `SimpleInterval | None` — The sub-interval of `t` for which the segment lies inside this region, or None if the segment misses it entirely.

**Implementation Details:**
- Key calls: `SimpleInterval.from_data`, `zip`, `abs`, `max`, `min`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:424 (GraphOfBoundingBoxes._segment_is_collision_free)`
- Test references: `test/semantic_digital_twin_test/test_geometry/test_box_corners.py:73 (test_a_segment_through_the_bounds_is_clipped_to_the_part_inside)`, `test/semantic_digital_twin_test/test_geometry/test_box_corners.py:82 (test_a_segment_that_misses_the_bounds_is_not_clipped)`

### Class `AxisAlignedBox`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L1516-L1725`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L1516-L1725) | **Bases:** `BoundsInterface[PointT]`, `ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 9 prod, 4 test

Shared behaviour for an axis-aligned box expressed over a fixed set of spatial axes.

`VolumetricBoundingBox` and `PlanarBoundingBox` differ only in which axes they
cover -- x, y, z versus x, y. Everything that depends only on that set of axes is
implemented here once; each subclass keeps its own fields (their count differs) and
the extras that are genuinely dimension-specific (`bloat`, `dimensions`,
`center`, ...).

#### `AxisAlignedBox._interval`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L1528-L1542`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L1528-L1542) (15 LOC)

```python
@staticmethod
def _interval(minimum: float, maximum: float, origin_component: Any) -> SimpleInterval
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `minimum`: `float` — The lower bound, relative to `origin_component`.
- `maximum`: `float` — The upper bound, relative to `origin_component`.
- `origin_component`: `Any` — The origin's coordinate along this axis.

**Returns:** `SimpleInterval` — The absolute interval this axis spans.

**Implementation Details:**
- Key calls: `SimpleInterval.from_data`, `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1788 (VolumetricBoundingBox.x_interval)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1795 (VolumetricBoundingBox.y_interval)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1802 (VolumetricBoundingBox.z_interval)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:2069 (PlanarBoundingBox.x_interval)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:2076 (PlanarBoundingBox.y_interval)`

#### `AxisAlignedBox.axes`

- **Kind:** `abstract_classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L1546-L1551`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L1546-L1551) (6 LOC)

```python
@classmethod
@abstractmethod
def axes(cls) -> tuple[SpatialVariables, ...]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `tuple[SpatialVariables, ...]` — The spatial axes this box type is expressed over, in a fixed order matching `_ordered_intervals`.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 1, tests: 0)
- Overridden by: `semantic_digital_twin.world_description.geometry.VolumetricBoundingBox.axes`, `semantic_digital_twin.world_description.geometry.PlanarBoundingBox.axes`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1566 (AxisAlignedBox.dimensionality)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1607 (AxisAlignedBox.simple_event)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1698 (AxisAlignedBox.transform_to_origin)`

#### `AxisAlignedBox._ordered_intervals`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L1555-L1559`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L1555-L1559) (5 LOC)

```python
@property
@abstractmethod
def _ordered_intervals(self) -> tuple[SimpleInterval, ...]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `tuple[SimpleInterval, ...]` — This box's interval along each of `axes`, in the same order.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.world_description.geometry.VolumetricBoundingBox._ordered_intervals`, `semantic_digital_twin.world_description.geometry.PlanarBoundingBox._ordered_intervals`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1607 (AxisAlignedBox.simple_event)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1613 (AxisAlignedBox.lower)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1617 (AxisAlignedBox.upper)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1638 (AxisAlignedBox.to_array_bounds)`

#### `AxisAlignedBox.dimensionality`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L1562-L1566`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L1562-L1566) (5 LOC)

```python
@classmethod
def dimensionality(cls) -> int
```

**Explanation:** Implementation defined in source.

**Returns:** `int` — The number of spatial axes this box type is expressed over.

**Implementation Details:**
- Key calls: `len`, `cls.axes`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:132 (GraphOfBoundingBoxes.dimensionality)`
- Test references: `test/semantic_digital_twin_test/test_geometry/test_box_corners.py:49 (test_the_corners_of_a_box_are_where_its_intervals_start_and_end)`

#### `AxisAlignedBox.contains`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L1569-L1576`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L1569-L1576) (8 LOC)

```python
@abstractmethod
def contains(self, point: PointT) -> bool
```

**Explanation:** Check whether this box contains a point.

**Parameters:**
- `point`: `PointT` — The point to check, in any reference frame.

**Returns:** `bool` — True if the box contains the point.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `semantic_digital_twin.world_description.geometry.VolumetricBoundingBox.contains`, `semantic_digital_twin.world_description.geometry.PlanarBoundingBox.contains`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py:306 (BoundingBoxCollection.contains)`

#### `AxisAlignedBox.get_points`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L1579-L1583`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L1579-L1583) (5 LOC)

```python
@abstractmethod
def get_points(self) -> list[PointT]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `list[PointT]` — This box's corners, in its own local frame.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Overridden by: `semantic_digital_twin.world_description.geometry.VolumetricBoundingBox.get_points`, `semantic_digital_twin.world_description.geometry.PlanarBoundingBox.get_points`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1690 (AxisAlignedBox.transform_to_origin)`
- Test references: `test/coraplex_test/test_tracy_montessori_demo.py:69 (test_the_closed_pads_stay_clear_of_the_table_at_every_pieces_grasp)`, `test/semantic_digital_twin_test/test_worlds/test_gcs.py:1046 (test_the_nearest_free_point_of_an_occupied_point_is_free_and_nearer_than_others)`

#### `AxisAlignedBox.from_simple_event`

- **Kind:** `abstract_classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L1587-L1597`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L1587-L1597) (11 LOC)

```python
@classmethod
@abstractmethod
def from_simple_event(cls, simple_event: SimpleEvent, origin: HomogeneousTransformationMatrix) -> list[Self]
```

**Explanation:** Create a list of bounding boxes from a simple random event.

**Parameters:**
- `simple_event`: `SimpleEvent` — The random event.
- `origin`: `HomogeneousTransformationMatrix` — The origin of the intersection.

**Returns:** `list[Self]` — The list of bounding boxes.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `semantic_digital_twin.world_description.geometry.VolumetricBoundingBox.from_simple_event`, `semantic_digital_twin.world_description.geometry.PlanarBoundingBox.from_simple_event`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1725 (AxisAlignedBox.intersection_with)`

#### `AxisAlignedBox.simple_event`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L1600-L1609`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L1600-L1609) (10 LOC)

```python
@property
def simple_event(self) -> SimpleEvent
```

**Explanation:** Read-only property returning `SimpleEvent.from_data({axis.value: interval for axis, interval in zip(self.axes(), self._ordered_intervals)})`.

**Returns:** `SimpleEvent` — The bounding box as a random event.

**Implementation Details:**
- Key calls: `SimpleEvent.from_data`, `zip`, `self.axes`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 13, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1720 (AxisAlignedBox.intersection_with)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1878 (VolumetricBoundingBox.contains)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:2135 (PlanarBoundingBox.contains)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_gcs.py:106 (graph_of_convex_sets_unit_box)`

#### `AxisAlignedBox.lower`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L1612-L1613`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L1612-L1613) (2 LOC)

```python
@property
def lower(self) -> PointT
```

**Explanation:** Returns the minimum corner point of the axis-aligned box by passing `[interval.lower for interval in self._ordered_intervals]` to `self._corner_at`.

**Returns:** `PointT`

**Implementation Details:**
- Key calls: `self._corner_at`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (8 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 8, tests: 3)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1487 (CoordinateBounds.clip_segment)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1639 (AxisAlignedBox.to_array_bounds)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1898 (VolumetricBoundingBox.from_simple_event)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:2171 (PlanarBoundingBox.from_simple_event)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:224 (Footprint.of)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:223 (Footprint.of)` (+2 more)
- Test references: `test/semantic_digital_twin_test/test_geometry/test_box_corners.py:44 (test_a_box_has_its_corners_as_points_of_its_own_type)`, `test/semantic_digital_twin_test/test_geometry/test_box_corners.py:50 (test_the_corners_of_a_box_are_where_its_intervals_start_and_end)`, `test/semantic_digital_twin_test/test_geometry/test_box_corners.py:55 (test_the_corners_of_a_box_are_in_the_frame_of_its_origin)`

#### `AxisAlignedBox.upper`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L1616-L1617`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L1616-L1617) (2 LOC)

```python
@property
def upper(self) -> PointT
```

**Explanation:** Returns the maximum corner point of the axis-aligned box by passing `[interval.upper for interval in self._ordered_intervals]` to `self._corner_at`.

**Returns:** `PointT`

**Implementation Details:**
- Key calls: `self._corner_at`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (8 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 8, tests: 3)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1487 (CoordinateBounds.clip_segment)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1640 (AxisAlignedBox.to_array_bounds)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1898 (VolumetricBoundingBox.from_simple_event)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:2171 (PlanarBoundingBox.from_simple_event)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:226 (Footprint.of)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:225 (Footprint.of)` (+2 more)
- Test references: `test/semantic_digital_twin_test/test_geometry/test_box_corners.py:44 (test_a_box_has_its_corners_as_points_of_its_own_type)`, `test/semantic_digital_twin_test/test_geometry/test_box_corners.py:51 (test_the_corners_of_a_box_are_where_its_intervals_start_and_end)`, `test/semantic_digital_twin_test/test_geometry/test_box_corners.py:56 (test_the_corners_of_a_box_are_in_the_frame_of_its_origin)`

#### `AxisAlignedBox._corner_at`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L1619-L1625`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L1619-L1625) (7 LOC)

```python
def _corner_at(self, coordinates: list[float]) -> PointT
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `coordinates`: `list[float]` — The corner's coordinate along each of `axes`.

**Returns:** `PointT` — The corner, in the reference frame of the box's origin.

**Implementation Details:**
- Key calls: `point_type`, `self.get_type_of_generic_parameter`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1613 (AxisAlignedBox.lower)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1617 (AxisAlignedBox.upper)`

#### `AxisAlignedBox.to_array_bounds`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L1627-L1641`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L1627-L1641) (15 LOC)

```python
def to_array_bounds(self) -> CoordinateBounds
```

**Explanation:** Extracts the box's lower and upper corner coordinates along its ordered spatial axes as plain `np.float64` vectors wrapped in a `CoordinateBounds` instance. Avoids symbolic CasADi overhead and works uniformly across 2D (`PlanarBoundingBox`) and 3D (`VolumetricBoundingBox`) subclasses, notably in `GraphOfBoundingBoxes.calculate_connectivity` and segment clipping.

**Contract (Docstring):** Express this bounding box's lower and upper corners as plain-float vectors.

Array-based, not `Point3`-based, for the same reason as
`from_array_bounds`: `semantic_digital_twin.world_description.graph_of_convex_sets.boxes.GraphOfBoundingBoxes.calculate_connectivity`
reads these generically across dimensionality, and a 2D box has no `Point3`
corners of its own.

**Returns:** `CoordinateBounds` — The corners, in the same frame as `origin`.

**Implementation Details:**
- Key calls: `CoordinateBounds`, `np.array`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 1, dynamic: 8, tests: 3)
- Cross-package callers: `experiments/src/experiments/free_space_volume_estimation.py:120 (ObstacleContainmentChecker.contains)`, `experiments/src/experiments/free_space_volume_estimation.py:214 (MonteCarloFreeSpaceSampler.search_space_volume)`, `experiments/src/experiments/free_space_volume_estimation.py:224 (MonteCarloFreeSpaceSampler.sample_points)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:221 (Footprint.of)`
- Test references: `test/semantic_digital_twin_test/test_geometry/test_box_corners.py:48 (test_the_corners_of_a_box_are_where_its_intervals_start_and_end)`, `test/semantic_digital_twin_test/test_geometry/test_box_corners.py:63 (test_a_box_gives_its_coordinates_as_bounds_that_clip_segments)`, `test/semantic_digital_twin_test/test_worlds/test_gcs_volume_figure.py:340 (test_every_panel_is_framed_to_the_same_volume)`

#### `AxisAlignedBox.from_array_bounds`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L1644-L1664`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L1644-L1664) (21 LOC)

```python
@classmethod
def from_array_bounds(cls, lower: npt.NDArray[np.float64], upper: npt.NDArray[np.float64], origin: HomogeneousTransformationMatrix) -> Self
```

**Explanation:** Rebuild a bounding box from the plain-float corners `to_array_bounds`
returns.

Array-based rather than `Point3`-based on purpose:
`semantic_digital_twin.world_description.graph_of_convex_sets.boxes.GraphOfBoundingBoxes.calculate_connectivity`
uses this to rebuild a box generically across dimensionality, and a 2D box has
no `Point3` corners to build from.

**Parameters:**
- `lower`: `npt.NDArray[np.float64]` — The lower corner.
- `upper`: `npt.NDArray[np.float64]` — The upper corner.
- `origin`: `HomogeneousTransformationMatrix` — The origin of the bounding box.

**Returns:** `Self` — The bounding box.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (4 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 0)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1707 (AxisAlignedBox.transform_to_origin)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:202 (GraphOfBoundingBoxes.calculate_connectivity)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py:380 (BoundingBoxCollection.from_simple_event)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py:449 (BoundingBoxCollection.bounding_box)`

#### `AxisAlignedBox.transform_to_origin`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L1666-L1709`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L1666-L1709) (44 LOC)

```python
def transform_to_origin(self, reference_T_new_origin: HomogeneousTransformationMatrix) -> Self
```

**Explanation:** Re-expresses this axis-aligned box relative to a new origin `reference_T_new_origin` by transforming all corners of the box into the new origin frame via `self.origin.reference_frame._world.transform` and taking the elementwise min/max across transformed corners. Returns a new axis-aligned box of the same concrete class via `from_array_bounds`.

**Contract (Docstring):** Transform the bounding box to a different reference frame.

**Parameters:**
- `reference_T_new_origin`: `HomogeneousTransformationMatrix` — The origin to express the box relative to.

**Returns:** `Self` — The box, re-expressed relative to `reference_T_new_origin`.

**Implementation Details:**
- Key calls: `self.__class__.from_array_bounds`, `np.max(list_reference_P_corner, axis=0).flatten`, `np.max`, `np.min(list_reference_P_corner, axis=0).flatten`, `np.min`, `len`, `self.axes`, `self_T_new_pose.to_np`, `HomogeneousTransformationMatrix.from_point_rotation_matrix(corner.to_point3() if isinstance(corner, Point2) else corner)`, `HomogeneousTransformationMatrix.from_point_rotation_matrix` (+7 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 3, tests: 5)
- Cross-package callers: `experiments/src/experiments/free_space_volume_estimation.py:99 (ObstacleContainmentChecker.for_shape)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/polygons.py:279 (_shape_to_convex_set)`
- Test references: `test/semantic_digital_twin_test/test_geometry/test_planar_bounding_box.py:37 (test_planar_bounding_box_transform_same_frame)`, `test/semantic_digital_twin_test/test_geometry/test_planar_bounding_box.py:63 (test_planar_bounding_box_transform_rotated)`, `test/semantic_digital_twin_test/test_geometry/test_volumetric_bounding_box.py:44 (test_volumetric_bounding_box_transform_same_frame)`, `test/semantic_digital_twin_test/test_geometry/test_volumetric_bounding_box.py:75 (test_volumetric_bounding_box_transform_different_frame)`, `test/semantic_digital_twin_test/test_geometry/test_volumetric_bounding_box.py:104 (test_volumetric_bounding_box_transform_rotated)`

#### `AxisAlignedBox.intersection_with`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L1711-L1725`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L1711-L1725) (15 LOC)

```python
def intersection_with(self, other: Self) -> Self | None
```

**Explanation:** Compute the intersection of two bounding boxes.

**Parameters:**
- `other`: `Self` — The other bounding box.

**Returns:** `Self | None` — The intersection of the two bounding boxes or None if they do not intersect.

**Implementation Details:**
- Key calls: `self.__class__.from_simple_event`, `result.is_empty`, `self.simple_event.intersection_with`, `other.transform_to_origin`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 3)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py:140 (Ripeness.stage)`
- Test references: `test/semantic_digital_twin_test/test_geometry/test_planar_bounding_box.py:163 (test_planar_bounding_box_intersection_with)`, `test/semantic_digital_twin_test/test_geometry/test_planar_bounding_box.py:179 (test_planar_bounding_box_intersection_with_disjoint_box_is_none)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_qualities.py:124 (test_stages_cover_the_ripeness_scale_without_overlap)`

### Class `VolumetricBoundingBox`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L1729-L2015`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L1729-L2015) | **Bases:** `AxisAlignedBox[Point3]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 50 prod, 50 test

An axis-aligned box in three-dimensional space.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `min_x` | `float` | *(required)* | The minimum x-coordinate of the bounding box, relative to the origin. |
| `min_y` | `float` | *(required)* | The minimum y-coordinate of the bounding box, relative to the origin. |
| `min_z` | `float` | *(required)* | The minimum z-coordinate of the bounding box, relative to the origin. |
| `max_x` | `float` | *(required)* | The maximum x-coordinate of the bounding box, relative to the origin. |
| `max_y` | `float` | *(required)* | The maximum y-coordinate of the bounding box, relative to the origin. |
| `max_z` | `float` | *(required)* | The maximum z-coordinate of the bounding box, relative to the origin. |
| `origin` | `HomogeneousTransformationMatrix` | *(required)* | The origin of the bounding box. |

#### `VolumetricBoundingBox.__hash__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L1769-L1773`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L1769-L1773) (5 LOC)

```python
def __hash__(self)
```

**Explanation:** Computes a hash from the 6-tuple `(min_x, min_y, min_z, max_x, max_y, max_z)` so bounding boxes can serve as dictionary keys (for example in `GraphOfBoundingBoxes.box_to_index_map`) and set elements.

**Implementation Details:**
- Key calls: `hash`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `VolumetricBoundingBox.axes`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L1776-L1777`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L1776-L1777) (2 LOC)

```python
@classmethod
def axes(cls) -> tuple[SpatialVariables, ...]
```

**Explanation:** Implementation defined in source.

**Returns:** `tuple[SpatialVariables, ...]` — The spatial axes this box type is expressed over, in a fixed order matching `_ordered_intervals`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.world_description.geometry.AxisAlignedBox.axes`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py:363 (BoundingBoxCollection.from_simple_event)`

#### `VolumetricBoundingBox._ordered_intervals`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L1780-L1781`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L1780-L1781) (2 LOC)

```python
@property
def _ordered_intervals(self) -> tuple[SimpleInterval, ...]
```

**Explanation:** Read-only property returning `(self.x_interval, self.y_interval, self.z_interval)`.

**Returns:** `tuple[SimpleInterval, ...]` — This box's interval along each of `axes`, in the same order.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.world_description.geometry.AxisAlignedBox._ordered_intervals) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.world_description.geometry.AxisAlignedBox._ordered_intervals`

#### `VolumetricBoundingBox.x_interval`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L1784-L1788`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L1784-L1788) (5 LOC)

```python
@property
def x_interval(self) -> SimpleInterval
```

**Explanation:** Read-only property returning `self._interval(self.min_x, self.max_x, self.origin.x)`.

**Returns:** `SimpleInterval` — The x interval of the bounding box.

**Implementation Details:**
- Key calls: `self._interval`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 3, tests: 6)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1781 (VolumetricBoundingBox._ordered_intervals)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1843 (VolumetricBoundingBox.center)`
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1389 (test_a_search_detects_within_its_cross_and_the_detection_margin)`, `test/semantic_digital_twin_test/test_geometry/test_planar_bounding_box.py:88 (test_planar_bounding_box_event_round_trip)`, `test/semantic_digital_twin_test/test_geometry/test_planar_bounding_box.py:89 (test_planar_bounding_box_event_round_trip)`, `test/semantic_digital_twin_test/test_geometry/test_volumetric_bounding_box.py:131 (test_event_casting)`, `test/semantic_digital_twin_test/test_geometry/test_volumetric_bounding_box.py:132 (test_event_casting)` (+1 more)

#### `VolumetricBoundingBox.y_interval`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L1791-L1795`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L1791-L1795) (5 LOC)

```python
@property
def y_interval(self) -> SimpleInterval
```

**Explanation:** Read-only property returning `self._interval(self.min_y, self.max_y, self.origin.y)`.

**Returns:** `SimpleInterval` — The y interval of the bounding box.

**Implementation Details:**
- Key calls: `self._interval`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 3, tests: 6)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1781 (VolumetricBoundingBox._ordered_intervals)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1844 (VolumetricBoundingBox.center)`
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1389 (test_a_search_detects_within_its_cross_and_the_detection_margin)`, `test/semantic_digital_twin_test/test_geometry/test_planar_bounding_box.py:90 (test_planar_bounding_box_event_round_trip)`, `test/semantic_digital_twin_test/test_geometry/test_planar_bounding_box.py:91 (test_planar_bounding_box_event_round_trip)`, `test/semantic_digital_twin_test/test_geometry/test_volumetric_bounding_box.py:134 (test_event_casting)`, `test/semantic_digital_twin_test/test_geometry/test_volumetric_bounding_box.py:135 (test_event_casting)` (+1 more)

#### `VolumetricBoundingBox.z_interval`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L1798-L1802`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L1798-L1802) (5 LOC)

```python
@property
def z_interval(self) -> SimpleInterval
```

**Explanation:** Read-only property returning `self._interval(self.min_z, self.max_z, self.origin.z)`.

**Returns:** `SimpleInterval` — The z interval of the bounding box.

**Implementation Details:**
- Key calls: `self._interval`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 2, tests: 4)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1781 (VolumetricBoundingBox._ordered_intervals)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1845 (VolumetricBoundingBox.center)`
- Test references: `test/coraplex_test/test_container_actions.py:157 (test_back_off_pose_clears_the_drawer_of_a_grasp_from_above)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1389 (test_a_search_detects_within_its_cross_and_the_detection_margin)`, `test/semantic_digital_twin_test/test_geometry/test_volumetric_bounding_box.py:136 (test_event_casting)`, `test/semantic_digital_twin_test/test_geometry/test_volumetric_bounding_box.py:137 (test_event_casting)`

#### `VolumetricBoundingBox.scale`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L1805-L1809`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L1805-L1809) (5 LOC)

```python
@property
def scale(self) -> Scale
```

**Explanation:** Returns the box's 3D extents as `Scale(self.depth, self.width, self.height)`.

**Returns:** `Scale` — The scale of the bounding box.

**Implementation Details:**
- Key calls: `Scale`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 24, tests: 3)
- Cross-package callers: `robokudo/src/robokudo/annotators/foundation_pose.py:374 (PoseVisualization.bounding_box)`
- Test references: `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:766 (test_a_shelf_keeps_its_own_pose_and_measured_height)`, `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:968 (_shelf_snapshot)`, `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:987 (_object_snapshot)`

#### `VolumetricBoundingBox.depth`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L1812-L1813`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L1812-L1813) (2 LOC)

```python
@property
def depth(self) -> float
```

**Explanation:** Returns the box's extent along the x-axis (`self.max_x - self.min_x`).

**Returns:** `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (5 sites) (cross-pkg: 5, intra-pkg: 4, dynamic: 1, tests: 0)
- Cross-package callers: `coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:478 (_duration_scale_from_body)`, `coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:506 (build_container_path)`, `coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:597 (build_surface_path)`, `coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:804 (build_cutting_path)`, `experiments/src/experiments/graph_of_convex_sets_experiments.py:587 (GraphOfConvexSetsFreespaceBenchmark._box_volume)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:1218 (MobileBase.base_radius)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1809 (VolumetricBoundingBox.scale)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1828 (VolumetricBoundingBox.volume)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1835 (VolumetricBoundingBox.dimensions)`

#### `VolumetricBoundingBox.height`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L1816-L1817`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L1816-L1817) (2 LOC)

```python
@property
def height(self) -> float
```

**Explanation:** Returns the box's extent along the z-axis (`self.max_z - self.min_z`).

**Returns:** `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (4 sites) (cross-pkg: 4, intra-pkg: 3, dynamic: 6, tests: 0)
- Cross-package callers: `coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:478 (_duration_scale_from_body)`, `coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:806 (build_cutting_path)`, `experiments/src/experiments/graph_of_convex_sets_experiments.py:587 (GraphOfConvexSetsFreespaceBenchmark._box_volume)`, `experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:675 (ShelfExtractor._layers_of_shelf)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1809 (VolumetricBoundingBox.scale)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1828 (VolumetricBoundingBox.volume)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1835 (VolumetricBoundingBox.dimensions)`

#### `VolumetricBoundingBox.width`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L1820-L1821`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L1820-L1821) (2 LOC)

```python
@property
def width(self) -> float
```

**Explanation:** Returns the box's extent along the y-axis (`self.max_y - self.min_y`).

**Returns:** `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (5 sites) (cross-pkg: 5, intra-pkg: 4, dynamic: 4, tests: 0)
- Cross-package callers: `coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:478 (_duration_scale_from_body)`, `coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:506 (build_container_path)`, `coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:598 (build_surface_path)`, `coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:805 (build_cutting_path)`, `experiments/src/experiments/graph_of_convex_sets_experiments.py:587 (GraphOfConvexSetsFreespaceBenchmark._box_volume)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:1218 (MobileBase.base_radius)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1809 (VolumetricBoundingBox.scale)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1828 (VolumetricBoundingBox.volume)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1835 (VolumetricBoundingBox.dimensions)`

#### `VolumetricBoundingBox.volume`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L1824-L1828`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L1824-L1828) (5 LOC)

```python
@property
def volume(self) -> float
```

**Explanation:** Returns the enclosed 3D volume of the bounding box as `self.depth * self.width * self.height`.

**Returns:** `float` — The volume the bounding box encloses.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 6, tests: 2)
- Polymorphic/dynamic production references: `experiments/src/experiments/graph_of_convex_sets_experiments.py:436 (GraphOfConvexSetsFreespaceBenchmark.run)`, `experiments/src/experiments/graph_of_convex_sets_experiments.py:608 (GraphOfConvexSetsFreespaceBenchmark._region_volume)`, `experiments/src/experiments/random_events_experiments/curved_region_approximation.py:197 (CoveringApproximation.intersection_over_union)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:353 (InsideRegion.compute_contained_fraction)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:357 (InsideRegion.compute_contained_fraction)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:765 (Mesh.volume)`
- Test references: `test/semantic_digital_twin_test/test_geometry/test_volumetric_bounding_box.py:148 (test_volume)`, `test/semantic_digital_twin_test/test_geometry/test_volumetric_bounding_box.py:156 (test_volume_of_a_flat_bounding_box_vanishes)`

#### `VolumetricBoundingBox.dimensions`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L1831-L1835`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L1831-L1835) (5 LOC)

```python
@property
def dimensions(self) -> list[float]
```

**Explanation:** Returns the bounding box extents along x, y, and z as the 3-element list `[self.depth, self.width, self.height]`.

**Returns:** `list[float]` — The dimensions of the bounding box as a list [width, depth, height].

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (4 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 12, tests: 5)
- Polymorphic/dynamic production references: `experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:153 (PreprocessedObject.from_sage10k_object)`, `experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:152 (PreprocessedObject.from_sage10k_object)`, `experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:151 (PreprocessedObject.from_sage10k_object)`, `experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:989 (Sage10kPreprocessingRun._streamed_raw_objects)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:500 (Sage10kObject.to_json)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:799 (Sage10kRoom._create_floor)` (+6 more)
- Test references: `test/robokudo_test/test_utils_annotation_conversion.py:438 (TestUtilsAnnotationConversion.test_bounding_box_3d_for_shape_size_converter_convert)`, `test/robokudo_test/test_utils_annotation_conversion.py:439 (TestUtilsAnnotationConversion.test_bounding_box_3d_for_shape_size_converter_convert)`, `test/robokudo_test/test_utils_annotation_conversion.py:440 (TestUtilsAnnotationConversion.test_bounding_box_3d_for_shape_size_converter_convert)`, `test/semantic_digital_twin_test/test_geometry/test_planar_bounding_box.py:69 (test_planar_bounding_box_transform_rotated)`, `test/semantic_digital_twin_test/test_geometry/test_volumetric_bounding_box.py:113 (test_volumetric_bounding_box_transform_rotated)`

#### `VolumetricBoundingBox.center`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L1838-L1847`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L1838-L1847) (10 LOC)

```python
@property
def center(self) -> Point3
```

**Explanation:** Returns the geometric center of the 3D bounding box as a `Point3` computed from `x_interval.center()`, `y_interval.center()`, and `z_interval.center()`, expressed in `self.origin.reference_frame`.

**Returns:** `Point3` — The center point of the bounding box, in the same frame as `origin`.

**Implementation Details:**
- Key calls: `Point3`, `self.x_interval.center`, `self.y_interval.center`, `self.z_interval.center`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 0, dynamic: 1, tests: 4)
- Cross-package callers: `robokudo/src/robokudo/annotators/foundation_pose.py:371 (PoseVisualization.bounding_box)`, `robokudo/src/robokudo/annotators/foundation_pose.py:1024 (FoundationPoseAnnotator.is_plausible_track)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_gcs.py:214 (test_a_body_left_out_of_the_obstacles_leaves_its_space_free)`, `test/semantic_digital_twin_test/test_worlds/test_gcs_figure.py:319 (test_adjacency_is_drawn_through_the_portal_the_sets_share)`, `test/semantic_digital_twin_test/test_worlds/test_gcs_figure.py:315 (test_adjacency_is_drawn_through_the_portal_the_sets_share)`, `test/semantic_digital_twin_test/test_worlds/test_gcs_figure.py:314 (test_adjacency_is_drawn_through_the_portal_the_sets_share)`

#### `VolumetricBoundingBox.bloat`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L1849-L1868`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L1849-L1868) (20 LOC)

```python
def bloat(self, x_amount: float=0.0, y_amount: float=0, z_amount: float=0) -> VolumetricBoundingBox
```

**Explanation:** Enlarges the bounding box by a given amount in all dimensions.

**Parameters:**
- `x_amount`: `float` = `0.0` — The amount to adjust minimum and maximum x-coordinates
- `y_amount`: `float` = `0` — The amount to adjust minimum and maximum y-coordinates
- `z_amount`: `float` = `0` — The amount to adjust minimum and maximum z-coordinates

**Returns:** `VolumetricBoundingBox` — New enlarged bounding box

**Implementation Details:**
- Key calls: `self.__class__`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (4 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 1)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:1001 (Wall.bloated_bounding_box_collection)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:999 (Wall.bloated_bounding_box_collection)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:2672 (SemanticEnvironmentAnnotation.build_bloated_obstacle_collection)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/polygons.py:279 (_shape_to_convex_set)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_gcs_figure.py:384 (test_convex_sets_keep_the_clearance_away_from_every_obstacle)`

#### `VolumetricBoundingBox.contains`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L1870-L1878`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L1870-L1878) (9 LOC)

```python
def contains(self, point: Point3) -> bool
```

**Explanation:** Tests whether `point` lies inside this 3D bounding box by transforming `point` into `self.origin.reference_frame` via `point.reference_frame._world.transform` and delegating membership evaluation to `self.simple_event.contains(item=(x, y, z))`.

**Contract (Docstring):** Check if the bounding box contains a point.

**Parameters:**
- `point`: `Point3` — The point to check, in any reference frame.

**Returns:** `bool` — True if the box contains the point.

**Implementation Details:**
- Key calls: `self.simple_event.contains`, `float`, `point.reference_frame._world.transform`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 6, tests: 3)
- Overrides: `semantic_digital_twin.world_description.geometry.AxisAlignedBox.contains`
- Cross-package callers: `coraplex/src/coraplex/perception.py:116 (PerceptionQuery.from_world)`
- Test references: `test/semantic_digital_twin_test/test_geometry/test_volumetric_bounding_box.py:166 (test_contains)`, `test/semantic_digital_twin_test/test_worlds/test_gcs.py:919 (test_node_of_point_answers_with_the_free_box_a_point_falls_into)`, `test/semantic_digital_twin_test/test_worlds/test_gcs.py:1118 (test_free_space_from_world_keeps_the_given_height_clearance_off_obstacles)`

#### `VolumetricBoundingBox.from_simple_event`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L1881-L1900`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L1881-L1900) (20 LOC)

```python
@classmethod
def from_simple_event(cls, simple_event: SimpleEvent, origin: HomogeneousTransformationMatrix) -> list[Self]
```

**Explanation:** Create a list of bounding boxes from a simple random event.

**Parameters:**
- `simple_event`: `SimpleEvent` — The random event.
- `origin`: `HomogeneousTransformationMatrix` — The origin of the intersection.

**Returns:** `list[Self]` — The list of bounding boxes.

**Implementation Details:**
- Key calls: `itertools.product`, `result.append`, `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.world_description.geometry.AxisAlignedBox.from_simple_event`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1725 (AxisAlignedBox.intersection_with)`

#### `VolumetricBoundingBox.enlarge`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L1902-L1926`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L1902-L1926) (25 LOC)

```python
def enlarge(self, min_x: float=0.0, min_y: float=0, min_z: float=0, max_x: float=0.0, max_y: float=0.0, max_z: float=0.0)
```

**Explanation:** Expands the bounding box bounds in place by subtracting `min_x`/`min_y`/`min_z` from the lower bounds and adding `max_x`/`max_y`/`max_z` to the upper bounds.

**Contract (Docstring):** Enlarge the axis-aligned bounding box by a given amount in-place.

**Parameters:**
- `min_x`: `float` = `0.0` — The amount to enlarge the minimum x-coordinate
- `min_y`: `float` = `0` — The amount to enlarge the minimum y-coordinate
- `min_z`: `float` = `0` — The amount to enlarge the minimum z-coordinate
- `max_x`: `float` = `0.0` — The amount to enlarge the maximum x-coordinate
- `max_y`: `float` = `0.0` — The amount to enlarge the maximum y-coordinate
- `max_z`: `float` = `0.0` — The amount to enlarge the maximum z-coordinate

**Implementation Details:**
- Mutates state: `self.max_x`, `self.max_y`, `self.max_z`, `self.min_x`, `self.min_y`, `self.min_z`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1935 (VolumetricBoundingBox.enlarge_all)`

#### `VolumetricBoundingBox.enlarge_all`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L1928-L1935`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L1928-L1935) (8 LOC)

```python
def enlarge_all(self, amount: float)
```

**Explanation:** Enlarge the axis-aligned bounding box in all dimensions by a given amount in-
place.

**Parameters:**
- `amount`: `float` — The amount to enlarge the bounding box

**Implementation Details:**
- Key calls: `self.enlarge`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:985 (HasSupportingSurface._2d_surface_sample_space_excluding_objects)`

#### `VolumetricBoundingBox.from_mesh`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L1938-L1959`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L1938-L1959) (22 LOC)

```python
@classmethod
def from_mesh(cls, mesh: trimesh.Trimesh, origin: HomogeneousTransformationMatrix) -> Self
```

**Explanation:** Factory classmethod that constructs a `VolumetricBoundingBox` from `mesh.bounds` (`[min_xyz, max_xyz]`) anchored at `origin`. Used by `Mesh.local_frame_bounding_box` and geometry utilities.

**Contract (Docstring):** Create a bounding box from a trimesh object.

**Parameters:**
- `mesh`: `trimesh.Trimesh` — The trimesh object.
- `origin`: `HomogeneousTransformationMatrix` — The origin of the bounding box.

**Returns:** `Self` — The bounding box.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 1, dynamic: 0, tests: 0)
- Cross-package callers: `segmind/src/segmind/datastructures/events.py:222 (AbstractContactEvent.__post_init__)`, `segmind/src/segmind/datastructures/events.py:229 (AbstractContactEvent.__post_init__)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:774 (Mesh.local_frame_bounding_box)`

#### `VolumetricBoundingBox.get_points`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L1961-L1972`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L1961-L1972) (12 LOC)

```python
def get_points(self) -> list[Point3]
```

**Explanation:** Get the 8 corners of the bounding box as Point3 objects.

**Returns:** `list[Point3]` — A list of Point3 objects representing the corners of the bounding box.

**Implementation Details:**
- Key calls: `Point3`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Overrides: `semantic_digital_twin.world_description.geometry.AxisAlignedBox.get_points`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:838 (Floor.get_default_root_kinematic_structure_entity_specification)`
- Test references: `test/coraplex_test/test_tracy_montessori_demo.py:69 (test_the_closed_pads_stay_clear_of_the_table_at_every_pieces_grasp)`, `test/semantic_digital_twin_test/test_worlds/test_gcs.py:1046 (test_the_nearest_free_point_of_an_occupied_point_is_free_and_nearer_than_others)`

#### `VolumetricBoundingBox.from_min_max`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L1975-L1990`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L1975-L1990) (16 LOC)

```python
@classmethod
def from_min_max(cls, min_point: Point3, max_point: Point3, origin: HomogeneousTransformationMatrix) -> Self
```

**Explanation:** Set the axis-aligned bounding box from a minimum and maximum point.

**Parameters:**
- `min_point`: `Point3` — The minimum point
- `max_point`: `Point3` — The maximum point
- `origin`: `HomogeneousTransformationMatrix`

**Returns:** `Self` — Returns `cls(*min_point.to_np()[:3], *max_point.to_np()[:3], origin=origin)`.

**Implementation Details:**
- Key calls: `cls`, `min_point.to_np`, `max_point.to_np`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:539 (Scale.to_bounding_box)`

#### `VolumetricBoundingBox.as_shape`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L1992-L2004`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L1992-L2004) (13 LOC)

```python
def as_shape(self) -> Box
```

**Explanation:** Converts this `VolumetricBoundingBox` into a renderable/collidable `Box` shape whose `scale` matches the box extents and whose `origin` is placed at the midpoint of `[min, max]` offset by `self.origin`'s translation in `self.origin.reference_frame`.

**Returns:** `Box`

**Implementation Details:**
- Key calls: `Box`, `HomogeneousTransformationMatrix.from_xyz_rpy`, `float`, `Scale`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:691 (PlaceIsOccupied.__call__)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_gcs.py:472 (test_from_world_with_rotated_box)`

#### `VolumetricBoundingBox.__eq__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L2006-L2015`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L2006-L2015) (10 LOC)

```python
def __eq__(self, other: VolumetricBoundingBox) -> bool
```

**Explanation:** Compares two `VolumetricBoundingBox` instances for floating-point equality across all six bounds via `np.isclose` and their `origin` matrices via `np.allclose`.

**Parameters:**
- `other`: `VolumetricBoundingBox`

**Returns:** `bool`

**Implementation Details:**
- Key calls: `np.isclose`, `np.allclose`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `PlanarBoundingBox`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L2019-L2194`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L2019-L2194) | **Bases:** `AxisAlignedBox[Point2]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 9 prod, 30 test

An axis-aligned box in the x-y plane, with no z-extent.

The planar counterpart to `VolumetricBoundingBox`: it represents a floor-plan
region rather than a volume, for graphs of convex sets that decompose free space
onto a single navigable plane instead of in three dimensions.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `min_x` | `float` | *(required)* | The minimum x-coordinate of the bounding box, relative to the origin. |
| `min_y` | `float` | *(required)* | The minimum y-coordinate of the bounding box, relative to the origin. |
| `max_x` | `float` | *(required)* | The maximum x-coordinate of the bounding box, relative to the origin. |
| `max_y` | `float` | *(required)* | The maximum y-coordinate of the bounding box, relative to the origin. |
| `origin` | `HomogeneousTransformationMatrix` | *(required)* | The origin of the bounding box. |

#### `PlanarBoundingBox.__hash__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L2053-L2054`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L2053-L2054) (2 LOC)

```python
def __hash__(self)
```

**Explanation:** Computes a hash from the 4-tuple `(min_x, min_y, max_x, max_y)` so planar bounding boxes can be indexed in dictionaries and sets.

**Implementation Details:**
- Key calls: `hash`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `PlanarBoundingBox.axes`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L2057-L2058`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L2057-L2058) (2 LOC)

```python
@classmethod
def axes(cls) -> tuple[SpatialVariables, ...]
```

**Explanation:** Implementation defined in source.

**Returns:** `tuple[SpatialVariables, ...]` — The spatial axes this box type is expressed over, in a fixed order matching `_ordered_intervals`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.world_description.geometry.AxisAlignedBox.axes`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/shape_collection.py:363 (BoundingBoxCollection.from_simple_event)`

#### `PlanarBoundingBox._ordered_intervals`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L2061-L2062`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L2061-L2062) (2 LOC)

```python
@property
def _ordered_intervals(self) -> tuple[SimpleInterval, ...]
```

**Explanation:** Read-only property returning `(self.x_interval, self.y_interval)`.

**Returns:** `tuple[SimpleInterval, ...]` — This box's interval along each of `axes`, in the same order.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.world_description.geometry.AxisAlignedBox._ordered_intervals) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.world_description.geometry.AxisAlignedBox._ordered_intervals`

#### `PlanarBoundingBox.x_interval`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L2065-L2069`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L2065-L2069) (5 LOC)

```python
@property
def x_interval(self) -> SimpleInterval
```

**Explanation:** Read-only property returning `self._interval(self.min_x, self.max_x, self.origin.x)`.

**Returns:** `SimpleInterval` — The x interval of the bounding box.

**Implementation Details:**
- Key calls: `self._interval`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 3, tests: 6)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:2062 (PlanarBoundingBox._ordered_intervals)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:2106 (PlanarBoundingBox.center)`
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1389 (test_a_search_detects_within_its_cross_and_the_detection_margin)`, `test/semantic_digital_twin_test/test_geometry/test_planar_bounding_box.py:88 (test_planar_bounding_box_event_round_trip)`, `test/semantic_digital_twin_test/test_geometry/test_planar_bounding_box.py:89 (test_planar_bounding_box_event_round_trip)`, `test/semantic_digital_twin_test/test_geometry/test_volumetric_bounding_box.py:131 (test_event_casting)`, `test/semantic_digital_twin_test/test_geometry/test_volumetric_bounding_box.py:132 (test_event_casting)` (+1 more)

#### `PlanarBoundingBox.y_interval`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L2072-L2076`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L2072-L2076) (5 LOC)

```python
@property
def y_interval(self) -> SimpleInterval
```

**Explanation:** Read-only property returning `self._interval(self.min_y, self.max_y, self.origin.y)`.

**Returns:** `SimpleInterval` — The y interval of the bounding box.

**Implementation Details:**
- Key calls: `self._interval`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 3, tests: 6)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:2062 (PlanarBoundingBox._ordered_intervals)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:2107 (PlanarBoundingBox.center)`
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1389 (test_a_search_detects_within_its_cross_and_the_detection_margin)`, `test/semantic_digital_twin_test/test_geometry/test_planar_bounding_box.py:90 (test_planar_bounding_box_event_round_trip)`, `test/semantic_digital_twin_test/test_geometry/test_planar_bounding_box.py:91 (test_planar_bounding_box_event_round_trip)`, `test/semantic_digital_twin_test/test_geometry/test_volumetric_bounding_box.py:134 (test_event_casting)`, `test/semantic_digital_twin_test/test_geometry/test_volumetric_bounding_box.py:135 (test_event_casting)` (+1 more)

#### `PlanarBoundingBox.depth`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L2079-L2080`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L2079-L2080) (2 LOC)

```python
@property
def depth(self) -> float
```

**Explanation:** Returns the planar bounding box's extent along the x-axis (`self.max_x - self.min_x`).

**Returns:** `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:2091 (PlanarBoundingBox.dimensions)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:2098 (PlanarBoundingBox.area)`

#### `PlanarBoundingBox.width`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L2083-L2084`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L2083-L2084) (2 LOC)

```python
@property
def width(self) -> float
```

**Explanation:** Returns the planar bounding box's extent along the y-axis (`self.max_y - self.min_y`).

**Returns:** `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 3, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:2091 (PlanarBoundingBox.dimensions)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:2098 (PlanarBoundingBox.area)`

#### `PlanarBoundingBox.dimensions`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L2087-L2091`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L2087-L2091) (5 LOC)

```python
@property
def dimensions(self) -> list[float]
```

**Explanation:** Returns the 2D extents of the planar bounding box as `[self.depth, self.width]`.

**Returns:** `list[float]` — The dimensions of the bounding box as a list [depth, width].

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 12, tests: 5)
- Cross-package callers: `coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py:130 (HoleOutline.aspect_ratio)`
- Test references: `test/robokudo_test/test_utils_annotation_conversion.py:438 (TestUtilsAnnotationConversion.test_bounding_box_3d_for_shape_size_converter_convert)`, `test/robokudo_test/test_utils_annotation_conversion.py:439 (TestUtilsAnnotationConversion.test_bounding_box_3d_for_shape_size_converter_convert)`, `test/robokudo_test/test_utils_annotation_conversion.py:440 (TestUtilsAnnotationConversion.test_bounding_box_3d_for_shape_size_converter_convert)`, `test/semantic_digital_twin_test/test_geometry/test_planar_bounding_box.py:69 (test_planar_bounding_box_transform_rotated)`, `test/semantic_digital_twin_test/test_geometry/test_volumetric_bounding_box.py:113 (test_volumetric_bounding_box_transform_rotated)`

#### `PlanarBoundingBox.area`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L2094-L2098`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L2094-L2098) (5 LOC)

```python
@property
def area(self) -> float
```

**Explanation:** Returns the 2D area enclosed by the planar bounding box as `self.depth * self.width`.

**Returns:** `float` — The area the bounding box encloses.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 23, tests: 23)
- Cross-package callers: `coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py:123 (HoleOutline.fill_ratio)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_multi_sim.py:261 (test_world_multi_sim_with_change)`, `test/semantic_digital_twin_test/test_geometry/test_planar_bounding_box.py:97 (test_planar_bounding_box_area)`, `test/semantic_digital_twin_test/test_geometry/test_planar_bounding_box.py:103 (test_planar_bounding_box_area_of_a_flat_bounding_box_vanishes)`, `test/semantic_digital_twin_test/test_procthor/test_procthor.py:148 (ProcTHORTestCase.test_room_get_world)`, `test/semantic_digital_twin_test/test_procthor/test_procthor.py:149 (ProcTHORTestCase.test_room_get_world)` (+18 more)

#### `PlanarBoundingBox.center`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L2101-L2109`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L2101-L2109) (9 LOC)

```python
@property
def center(self) -> Point2
```

**Explanation:** Returns the geometric center of the planar bounding box as a `Point2` computed from `x_interval.center()` and `y_interval.center()`, expressed in `self.origin.reference_frame`.

**Returns:** `Point2` — The center of the bounding box, in the same frame as `origin`.

**Implementation Details:**
- Key calls: `Point2`, `self.x_interval.center`, `self.y_interval.center`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 5)
- Polymorphic/dynamic production references: `coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py:292 (BoardGeometry.holes_through)`, `coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py:482 (ShapeSortingBoard.lid_around_its_holes)`, `coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py:475 (ShapeSortingBoard.lid_around_its_holes)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:369 (GraphOfBoundingBoxes.path_from_to)`
- Test references: `test/semantic_digital_twin_test/test_geometry/test_planar_bounding_box.py:137 (test_planar_bounding_box_center)`, `test/semantic_digital_twin_test/test_worlds/test_gcs.py:214 (test_a_body_left_out_of_the_obstacles_leaves_its_space_free)`, `test/semantic_digital_twin_test/test_worlds/test_gcs_figure.py:319 (test_adjacency_is_drawn_through_the_portal_the_sets_share)`, `test/semantic_digital_twin_test/test_worlds/test_gcs_figure.py:315 (test_adjacency_is_drawn_through_the_portal_the_sets_share)`, `test/semantic_digital_twin_test/test_worlds/test_gcs_figure.py:314 (test_adjacency_is_drawn_through_the_portal_the_sets_share)`

#### `PlanarBoundingBox.bloat`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L2111-L2125`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L2111-L2125) (15 LOC)

```python
def bloat(self, x_amount: float=0.0, y_amount: float=0.0) -> PlanarBoundingBox
```

**Explanation:** Enlarges the bounding box by a given amount in both dimensions.

**Parameters:**
- `x_amount`: `float` = `0.0` — The amount to adjust minimum and maximum x-coordinates
- `y_amount`: `float` = `0.0` — The amount to adjust minimum and maximum y-coordinates

**Returns:** `PlanarBoundingBox` — New enlarged bounding box

**Implementation Details:**
- Key calls: `self.__class__`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (4 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 2)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:1001 (Wall.bloated_bounding_box_collection)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:999 (Wall.bloated_bounding_box_collection)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:2672 (SemanticEnvironmentAnnotation.build_bloated_obstacle_collection)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/polygons.py:279 (_shape_to_convex_set)`
- Test references: `test/semantic_digital_twin_test/test_geometry/test_planar_bounding_box.py:147 (test_planar_bounding_box_bloat)`, `test/semantic_digital_twin_test/test_worlds/test_gcs_figure.py:384 (test_convex_sets_keep_the_clearance_away_from_every_obstacle)`

#### `PlanarBoundingBox.contains`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L2127-L2135`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L2127-L2135) (9 LOC)

```python
def contains(self, point: Point2) -> bool
```

**Explanation:** Tests whether `point` (`Point2`) lies inside this planar bounding box by transforming it into `self.origin.reference_frame` via `point.reference_frame._world.transform` and checking `self.simple_event.contains(item=(x, y))`.

**Contract (Docstring):** Check if the bounding box contains a point.

**Parameters:**
- `point`: `Point2` — The point to check, in any reference frame.

**Returns:** `bool` — True if the box contains the point.

**Implementation Details:**
- Key calls: `self.simple_event.contains`, `float`, `point.reference_frame._world.transform`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 4)
- Overrides: `semantic_digital_twin.world_description.geometry.AxisAlignedBox.contains`
- Polymorphic/dynamic production references: `coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py:481 (ShapeSortingBoard.lid_around_its_holes)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:260 (GraphOfBoundingBoxes._node_of_point)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:275 (GraphOfBoundingBoxes.node_of_point)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:289 (GraphOfBoundingBoxes.is_free)`
- Test references: `test/semantic_digital_twin_test/test_geometry/test_planar_bounding_box.py:117 (test_planar_bounding_box_contains)`, `test/semantic_digital_twin_test/test_geometry/test_planar_bounding_box.py:131 (test_planar_bounding_box_does_not_contain_a_point_outside)`, `test/semantic_digital_twin_test/test_worlds/test_gcs.py:919 (test_node_of_point_answers_with_the_free_box_a_point_falls_into)`, `test/semantic_digital_twin_test/test_worlds/test_gcs.py:1118 (test_free_space_from_world_keeps_the_given_height_clearance_off_obstacles)`

#### `PlanarBoundingBox.extrude`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L2137-L2153`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L2137-L2153) (17 LOC)

```python
def extrude(self, half_height: float) -> VolumetricBoundingBox
```

**Explanation:** Extrude this floor-plan box into a 3D slab, centered on the plane it was built
on.

**Parameters:**
- `half_height`: `float` — Half the thickness of the resulting slab.

**Returns:** `VolumetricBoundingBox` — The slab, in the same frame as `origin`.

**Implementation Details:**
- Key calls: `VolumetricBoundingBox`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/semantic_digital_twin_test/test_worlds/test_gcs_spawn_region.py:69 (test_spawn_as_region)`

#### `PlanarBoundingBox.from_simple_event`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L2156-L2172`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L2156-L2172) (17 LOC)

```python
@classmethod
def from_simple_event(cls, simple_event: SimpleEvent, origin: HomogeneousTransformationMatrix) -> list[Self]
```

**Explanation:** Create a list of bounding boxes from a simple random event.

**Parameters:**
- `simple_event`: `SimpleEvent` — The random event.
- `origin`: `HomogeneousTransformationMatrix` — The origin of the intersection.

**Returns:** `list[Self]` — The list of bounding boxes.

**Implementation Details:**
- Key calls: `itertools.product`, `result.append`, `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.world_description.geometry.AxisAlignedBox.from_simple_event`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1725 (AxisAlignedBox.intersection_with)`

#### `PlanarBoundingBox.get_points`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L2174-L2185`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L2174-L2185) (12 LOC)

```python
def get_points(self) -> list[Point2]
```

**Explanation:** Get the 4 corners of the bounding box as `Point2` objects, in the box's own
local frame.

**Returns:** `list[Point2]` — A list of Point2 objects representing the corners of the bounding box.

**Implementation Details:**
- Key calls: `Point2`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.world_description.geometry.AxisAlignedBox.get_points) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `semantic_digital_twin.world_description.geometry.AxisAlignedBox.get_points`
- Test references: `test/coraplex_test/test_tracy_montessori_demo.py:69 (test_the_closed_pads_stay_clear_of_the_table_at_every_pieces_grasp)`, `test/semantic_digital_twin_test/test_worlds/test_gcs.py:1046 (test_the_nearest_free_point_of_an_occupied_point_is_free_and_nearer_than_others)`

#### `PlanarBoundingBox.__eq__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:L2187-L2194`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py#L2187-L2194) (8 LOC)

```python
def __eq__(self, other: PlanarBoundingBox) -> bool
```

**Explanation:** Compares two `PlanarBoundingBox` instances for approximate numerical equality across all four bounds (`np.isclose`) and `origin` (`np.allclose`).

**Parameters:**
- `other`: `PlanarBoundingBox`

**Returns:** `bool`

**Implementation Details:**
- Key calls: `np.isclose`, `np.allclose`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
