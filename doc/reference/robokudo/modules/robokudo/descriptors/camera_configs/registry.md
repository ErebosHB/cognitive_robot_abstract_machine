[Master Index](../../../../../README.md) / [Package Guide (`robokudo`)](../../../../README.md)

# Module `robokudo.descriptors.camera_configs.registry`

- **Source:** [`robokudo/src/robokudo/descriptors/camera_configs/registry.py`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/registry.py) (76 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Implements `CameraConfigRegistry`, a dynamic plugin discovery registry that recursively walks a package (`robokudo.descriptors.camera_configs` by default), discovers `BaseCameraConfig` subclasses, and maps their unique `registry_name` identifiers to config classes while rejecting conflicting duplicates.

> **Module docstring:** The registry of camera configuration classes, which creates a configuration from its
registry name.

## Contents

- **Classes:** [`CameraConfigRegistry`](#class-cameraconfigregistry) (2 methods)

## Classes

### Class `CameraConfigRegistry`

**Source:** [`robokudo/src/robokudo/descriptors/camera_configs/registry.py:L16-L73`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/registry.py#L16-L73) | **Class references:** 3 prod, 11 test

Registry for camera config classes.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_registry` | `dict[str, type[BaseCameraConfig]]` | `{}` | Map of camera config registry name to their class. |

#### `CameraConfigRegistry.register_all`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/descriptors/camera_configs/registry.py:L27-L56`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/registry.py#L27-L56) (30 LOC)

```python
@classmethod
def register_all(cls, *, package_name: str='robokudo.descriptors.camera_configs') -> None
```

**Explanation:** Dynamically imports `package_name` (default `"robokudo.descriptors.camera_configs"`), walks all submodules via `pkgutil.walk_packages`, and registers every concrete `BaseCameraConfig` subclass under its `registry_name` key in `cls._registry`. Raises `ValueError` if two distinct classes attempt to claim the same `registry_name`.

**Contract (Docstring):** Register all camera configs of the given package to the camera config registry.

**Parameters:**
- `package_name`: `str` = `'robokudo.descriptors.camera_configs'` — The name of the package to register camera configs from.

**Returns:** `None`

**Implementation Details:**
- Key calls: `pkgutil.walk_packages`, `importlib.import_module`, `module.__dict__.items`, `isinstance`, `issubclass`, `ValueError`
- Raises: `ImportError` (If the given package cannot be imported.); `ValueError` (If there is a duplicate registry name with conflicting classes.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `robokudo/src/robokudo/descriptors/camera_configs/registry.py:76 (<module>)`
- Test references: `test/robokudo_test/test_camera_registry.py:66 (TestCameraConfigRegistry.test_camera_registry_register_multiple_times)`, `test/robokudo_test/test_camera_registry.py:67 (TestCameraConfigRegistry.test_camera_registry_register_multiple_times)`, `test/robokudo_test/test_camera_registry.py:80 (TestCameraConfigRegistry.test_camera_registry_registration_conflict)`

#### `CameraConfigRegistry.create_config`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/descriptors/camera_configs/registry.py:L59-L73`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/registry.py#L59-L73) (15 LOC)

```python
@classmethod
def create_config(cls, *, config_type: str, **kwargs: Any) -> Any
```

**Explanation:** Create a camera config instance based on the given config type.

**Parameters:**
- `config_type`: `str` — The type of the camera config to create.
- `**kwargs`: `Any`

**Returns:** `Any` — Returns `config_class(**kwargs)`.

**Implementation Details:**
- Key calls: `config_class`, `ValueError`, `cls._registry.keys`, `cls._registry.get`
- Raises: `TypeError` (If the keyword arguments are invalid for the camera config class.); `ValueError` (If the given config type is not registered.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `robokudo/src/robokudo/descriptors/factories/cr_descriptor_factory.py:102 (CollectionReaderDescriptorFactory.create_descriptor)`
- Test references: `test/robokudo_test/test_camera_registry.py:25 (TestCameraConfigRegistry.test_camera_registry_valid_camera_name)`, `test/robokudo_test/test_camera_registry.py:33 (TestCameraConfigRegistry.test_camera_registry_invalid_camera_name)`, `test/robokudo_test/test_camera_registry.py:42 (TestCameraConfigRegistry.test_camera_registry_valid_additional_config)`, `test/robokudo_test/test_camera_registry.py:57 (TestCameraConfigRegistry.test_camera_registry_invalid_additional_config)`
