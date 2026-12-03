[Master Index](../../../../../README.md) / [Package Guide (`robokudo`)](../../../../README.md)

# Module `robokudo.descriptors.camera_configs.config_ray_tracing`

- **Source:** [`robokudo/src/robokudo/descriptors/camera_configs/config_ray_tracing.py`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/config_ray_tracing.py) (112 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 3 classes, 0 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Defines `WorldDescriptorSource`, `RuntimeRobotWorldSource`, and `RayTracingCameraConfiguration` (registered as `ray_tracing`) for `RayTracingCameraInterface`. Selects whether to render a standalone descriptor world (`world_semdt_raytracer_tabletop` by default) or a robot's camera inside the live runtime world using `BodyColorRenderingMode`.

> **Module docstring:** The camera configuration that renders images by ray tracing a world, and the sources that
world can come from.

## Contents

- **Classes:** [`WorldDescriptorSource`](#class-worlddescriptorsource) (0 methods), [`RuntimeRobotWorldSource`](#class-runtimerobotworldsource) (0 methods), [`RayTracingCameraConfiguration`](#class-raytracingcameraconfiguration) (1 methods)

## Classes

### Class `WorldDescriptorSource`

**Source:** [`robokudo/src/robokudo/descriptors/camera_configs/config_ray_tracing.py:L30-L53`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/config_ray_tracing.py#L30-L53) | **Decorators:** `@dataclass(slots=True, kw_only=True)` | **Class references:** 10 prod, 16 test

Load a standalone semantic world and camera from a world descriptor.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `ros_package` | `str` | `'robokudo'` | ROS package containing the world descriptor module. |
| `descriptor_name` | `str` | `'world_semdt_raytracer_tabletop'` | Module in `descriptors/worlds` that defines `WorldDescriptor`. |
| `camera_name` | `PrefixedName \| None` | `None` | Exact semantic camera name, or `None` for the descriptor's sole camera. |
| `camera_pose` | `HomogeneousTransformationMatrix \| None` | `None` | Optional initial pose for the selected camera root. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `RuntimeRobotWorldSource`

**Source:** [`robokudo/src/robokudo/descriptors/camera_configs/config_ray_tracing.py:L57-L69`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/config_ray_tracing.py#L57-L69) | **Decorators:** `@dataclass(slots=True, kw_only=True)` | **Class references:** 3 prod, 5 test

Select a robot camera from RoboKudo's runtime semantic world.

.. todo::
    Replace the current global runtime-world lookup with the synchronized world
    reference once `WorldSynchronizer` provides that API.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `robot_name` | `PrefixedName \| None` | `None` | Exact robot name, or `None` when the runtime world contains one robot. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `RayTracingCameraConfiguration`

**Source:** [`robokudo/src/robokudo/descriptors/camera_configs/config_ray_tracing.py:L76-L112`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/config_ray_tracing.py#L76-L112) | **Bases:** `BaseCameraConfig` | **Decorators:** `@dataclass(slots=True, kw_only=True)` | **Class references:** 10 prod, 18 test

Configuration for a simulated RGB-D camera backed by SemDT's RayTracer.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `interface_type` | `str` | `'RayTracingCameraInterface'` | Camera interface selected by the collection-reader factory. |
| `source` | `WorldDescriptorSource \| RuntimeRobotWorldSource` | `field(default_factory=WorldDescriptorSource)` | World source and camera-selection policy used for rendering. |
| `color_to_depth_ratio` | `ColorToDepthRatio` | `field(default_factory=ColorToDepthRatio)` | Scale factor from RGB image to depth image resolution. |
| `rgb_mode` | `ColorRenderingMode` | `field(default_factory=BodyColorRenderingMode)` | Method used to create the rendered color image. |

#### `RayTracingCameraConfiguration.registry_name`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/descriptors/camera_configs/config_ray_tracing.py:L82-L86`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/config_ray_tracing.py#L82-L86) (5 LOC)

```python
@classproperty
def registry_name(cls) -> str
```

**Explanation:** Identifier selecting this camera configuration.

**Returns:** `str` — Returns `'ray_tracing'`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 7, tests: 2)
- Intra-package callers: `robokudo/src/robokudo/descriptors/analysis_engines/semdt_raytracer_demo.py:48 (AnalysisEngine.implementation)`, `robokudo/src/robokudo/descriptors/analysis_engines/semdt_raytracer_query_demo.py:52 (AnalysisEngine.implementation)`, `robokudo/src/robokudo/descriptors/factories/cr_descriptor_factory.py:79 (CollectionReaderDescriptorFactory._camera_interface_types)`
- Test references: `test/robokudo_test/test_full_ae_execution.py:237 (TestFullAEExecution.test_run_semdt_raytracer_ae_successfully)`, `test/robokudo_test/test_full_ae_execution.py:327 (TestFullAEExecution.test_run_semdt_raytracer_tabletop_ae_loads_mesh_world_descriptor)`
