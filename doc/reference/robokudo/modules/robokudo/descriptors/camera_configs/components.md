[Master Index](../../../../../README.md) / [Package Guide (`robokudo`)](../../../../README.md)

# Module `robokudo.descriptors.camera_configs.components`

- **Source:** [`robokudo/src/robokudo/descriptors/camera_configs/components.py`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/components.py) (183 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 7 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Defines composable camera-configuration mixin dataclasses (`DepthComponent`, `ColorComponent`, `RGBDComponent`, `TfComponent`, `StaticCameraTransformComponent`, `StableViewpointComponent`, `WorldDescriptorComponent`) encapsulating ROS topics, compressed transport hints, TF lookup/stability tolerances, static camera poses, and world descriptor names.

> **Module docstring:** The components a camera configuration combines: depth and color settings, the source of
the camera pose and the world descriptor of a camera.

## Contents

- **Classes:** [`DepthComponent`](#class-depthcomponent) (0 methods), [`ColorComponent`](#class-colorcomponent) (0 methods), [`TfComponent`](#class-tfcomponent) (0 methods), [`StaticCameraTransformComponent`](#class-staticcameratransformcomponent) (0 methods), [`StableViewpointComponent`](#class-stableviewpointcomponent) (0 methods), [`WorldDescriptorComponent`](#class-worlddescriptorcomponent) (0 methods), [`RGBDComponent`](#class-rgbdcomponent) (0 methods)

## Classes

### Class `DepthComponent`

**Source:** [`robokudo/src/robokudo/descriptors/camera_configs/components.py:L19-L37`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/components.py#L19-L37) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

Camera component with configuration for depth input data.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `topic_depth` | `str` | *(required)* | ROS depth topic name. Must be set by camera configs using this component. |
| `depthOffset` | `int` | `0` | Depth offset. |
| `depth_hints` | `str` | `'compressedDepth'` | Datatype hint for the depth topic. For example: 'compressedDepth' or 'raw'. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ColorComponent`

**Source:** [`robokudo/src/robokudo/descriptors/camera_configs/components.py:L41-L64`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/components.py#L41-L64) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

Camera component with configuration for color input data.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `topic_camera_info` | `str` | *(required)* | ROS camera info topic name. Must be set by camera configs using this component. |
| `topic_color` | `str` | *(required)* | ROS color topic name. Must be set by camera configs using this component. |
| `filter_blurred_images` | `bool` | `True` | Flag to enable/disable filtering of blurred images |
| `color_hints` | `str` | `'compressed'` | Datatype hint for the color topic. For example: 'compressed' or 'raw'. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `TfComponent`

**Source:** [`robokudo/src/robokudo/descriptors/camera_configs/components.py:L68-L107`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/components.py#L68-L107) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 18 prod, 8 test

Camera component with configuration for transform handling.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `tf_from` | `str` | *(required)* | Frame ID of the camera's optical frame. Must be set by camera configs using this component. |
| `tf_to` | `str` | `'map'` | World frame ID to transform the camera's optical frame to. |
| `lookup_viewpoint` | `bool` | `True` | Whether to lookup the viewpoint between the camera and the world. |
| `camera_pose_timeout` | `timedelta` | `timedelta(seconds=0.1)` | How long to wait for TF to provide the camera pose at the acquisition time of a frame; a frame without one by then is dropped. |
| `tolerated_camera_pose_distance` | `float` | `0.05` | How far, in meters, a shared world may place a camera that belongs to a robot model another process serves, such as a robot's head camera, away from where TF places it before a warning is logged. Perceived objects are placed with the TF pose, so beyond this they may be misplaced relative to the robot in the world. |
| `tolerated_camera_pose_angle` | `float` | `math.radians(5.0)` | How far, in radians, a shared world may turn a camera that belongs to a robot model another process serves away from how TF turns it before a warning is logged, as for `tolerated_camera_pose_distance`. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `StaticCameraTransformComponent`

**Source:** [`robokudo/src/robokudo/descriptors/camera_configs/components.py:L111-L131`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/components.py#L111-L131) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 0 test

Camera component with configuration for a fixed camera transform.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `static_camera_transform_enabled` | `bool` | `False` | Whether to write a configured static camera transform into each CAS. |
| `static_world_frame` | `str` | `'map'` | World frame ID for the configured static camera transform. |
| `static_world_T_camera` | `HomogeneousTransformationMatrix` | `field(default_factory=HomogeneousTransformationMatrix)` | Camera pose relative to the configured world frame. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `StableViewpointComponent`

**Source:** [`robokudo/src/robokudo/descriptors/camera_configs/components.py:L135-L153`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/components.py#L135-L153) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 14 prod, 0 test

Camera component with configuration for viewpoint stabilization.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `only_stable_viewpoints` | `bool` | `True` | Flag to use only stable viewpoints |
| `max_viewpoint_distance` | `float` | `0.01` | Maximum allowed distance for viewpoint changes |
| `max_viewpoint_rotation` | `float` | `1.0` | Maximum allowed rotation for viewpoint changes |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `WorldDescriptorComponent`

**Source:** [`robokudo/src/robokudo/descriptors/camera_configs/components.py:L157-L165`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/components.py#L157-L165) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 16 prod, 0 test

Camera component with configuration for world descriptors.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `world_descriptor` | `str` | `'world_iai_kitchen20'` | Filename of the world descriptor configuration |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `RGBDComponent`

**Source:** [`robokudo/src/robokudo/descriptors/camera_configs/components.py:L169-L183`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/components.py#L169-L183) | **Bases:** `DepthComponent`, `ColorComponent` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 12 prod, 0 test

Camera component with configuration for RGB-D input data.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `color_to_depth_ratio` | `ColorToDepthRatio` | `field(default_factory=ColorToDepthRatio)` | Size of the depth image relative to the color image, for example half along both axes for a 640x480 depth image next to a 1280x960 color image. |
| `hi_res_mode` | `bool` | `False` | Setting this to true will apply some workarounds to match the depth data to RGB on the Kinect. |

*No methods defined directly on this class (pure data/enum/marker class).*
