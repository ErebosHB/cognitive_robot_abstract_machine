[Master Index](../../../../../README.md) / [Package Guide (`robokudo`)](../../../../README.md)

# Module `robokudo.descriptors.factories.cr_descriptor_factory`

- **Source:** [`robokudo/src/robokudo/descriptors/factories/cr_descriptor_factory.py`](../../../../../../../robokudo/src/robokudo/descriptors/factories/cr_descriptor_factory.py) (108 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Implements `CollectionReaderDescriptorFactory`, mapping registered camera source names (`mongodb`, `kinect`, `realsense`, `tiago`, `opencv`, `orbbec`, `filereader`, `ray_tracing`, `hsr_ros2`, `stereo`, `foundation_stereo`, `zed`, etc.) to their concrete `CameraInterface` classes and constructing `CollectionReaderAnnotator.Descriptor` objects via `CameraConfigRegistry.create_config`.

> **Module docstring:** Construct collection readers for registered camera sources.

## Contents

- **Classes:** [`CollectionReaderDescriptorFactory`](#class-collectionreaderdescriptorfactory) (2 methods)

## Classes

### Class `CollectionReaderDescriptorFactory`

**Source:** [`robokudo/src/robokudo/descriptors/factories/cr_descriptor_factory.py:L59-L108`](../../../../../../../robokudo/src/robokudo/descriptors/factories/cr_descriptor_factory.py#L59-L108) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 50 prod, 19 test

Factory class for creating CollectionReader descriptors.

#### `CollectionReaderDescriptorFactory._camera_interface_types`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/descriptors/factories/cr_descriptor_factory.py:L65-L84`](../../../../../../../robokudo/src/robokudo/descriptors/factories/cr_descriptor_factory.py#L65-L84) (20 LOC)

```python
@classproperty
def _camera_interface_types(cls) -> dict[str, type[CameraInterface]]
```

**Explanation:** Map registered sources to their acquisition implementations.

**Returns:** `dict[str, type[CameraInterface]]` — Returns `{MongoCameraConfig.registry_name: StorageReaderInterface, KinectCameraConfig.registry_name: KinectCameraInterface, KinectWoTfCameraConfig.registry_name: KinectCameraInterface, Real`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/descriptors/factories/cr_descriptor_factory.py:105 (CollectionReaderDescriptorFactory.create_descriptor)`

#### `CollectionReaderDescriptorFactory.create_descriptor`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/descriptors/factories/cr_descriptor_factory.py:L88-L108`](../../../../../../../robokudo/src/robokudo/descriptors/factories/cr_descriptor_factory.py#L88-L108) (21 LOC)

```python
@staticmethod
@called_positionally
def create_descriptor(*, camera: str, **kwargs: Any) -> CollectionReaderAnnotator.Descriptor
```

**Explanation:** Create a CollectionReader descriptor for the specified camera.

**Parameters:**
- `camera`: `str` — The name of the camera to create a descriptor for.
- `**kwargs`: `Any` — Additional keyword arguments to pass to the camera configuration.

**Returns:** `CollectionReaderAnnotator.Descriptor` — A CollectionReader descriptor for the specified camera.

**Implementation Details:**
- Key calls: `CollectionReaderAnnotator.Descriptor`, `CollectionReaderDescriptorFactory._camera_interface_types[camera]`, `CameraConfigRegistry.create_config`
- Raises: `TypeError` (If the keyword arguments are invalid for the camera config class.); `ValueError` (If the given camera config name is not registered in the camera config registry.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (32 sites) (cross-pkg: 0, intra-pkg: 32, dynamic: 0, tests: 12)
- Intra-package callers: `robokudo/src/robokudo/descriptors/analysis_engines/annotations_from_storage.py:72 (AnalysisEngine.implementation)`, `robokudo/src/robokudo/descriptors/analysis_engines/demo.py:86 (AnalysisEngine.implementation)`, `robokudo/src/robokudo/descriptors/analysis_engines/demo_from_storage.py:51 (AnalysisEngine.implementation)`, `robokudo/src/robokudo/descriptors/analysis_engines/demo_subtree.py:39 (AnalysisEngine.implementation)`, `robokudo/src/robokudo/descriptors/analysis_engines/demo_usb_camera.py:80 (AnalysisEngine.implementation)`, `robokudo/src/robokudo/descriptors/analysis_engines/filereader.py:92 (AnalysisEngine.implementation)` (+26 more)
- Test references: `test/robokudo_test/test_cr_descriptor_factory.py:32 (TestCrDescriptorFactory.test_cr_descriptor_factory_valid_interface_name)`, `test/robokudo_test/test_cr_descriptor_factory.py:42 (TestCrDescriptorFactory.test_cr_descriptor_factory_invalid_interface_name)`, `test/robokudo_test/test_cr_descriptor_factory.py:58 (TestCrDescriptorFactory.test_cr_descriptor_factory_valid_additional_config)`, `test/robokudo_test/test_cr_descriptor_factory.py:76 (TestCrDescriptorFactory.test_cr_descriptor_factory_invalid_additional_config)`, `test/robokudo_test/test_full_ae_execution.py:60 (TestFullAEExecution.test_run_simple_ae_successfully)` (+7 more)
