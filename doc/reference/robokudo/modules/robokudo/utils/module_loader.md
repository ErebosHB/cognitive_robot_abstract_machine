[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.utils.module_loader`

- **Source:** [`robokudo/src/robokudo/utils/module_loader.py`](../../../../../../robokudo/src/robokudo/utils/module_loader.py) (337 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 2 classes, 0 top-level functions, 12 total functions/methods (5 active, 6 test-only, 1 unreferenced)

## Overview

Implements `RobokudoModuleType` and `ModuleLoader`, the dynamic plugin loader used by RoboKudo executables and annotators to import or reload Analysis Engines (`load_ae`), annotators, camera configs, I/O modules, world descriptors (`load_world_descriptor`), tree components, types, and utilities by ROS package and module name.

> **Module docstring:** Dynamic module loading utilities for Robokudo.

This module provides functionality for dynamically loading Robokudo modules and components.
It supports loading:

* Analysis engines
* Annotators
* Camera configurations
* Action servers
* IO modules
* World descriptors
* Tree components
* Types and utilities

The module handles:

* ROS package path resolution
* Module type management
* Dynamic module importing
* File path resolution

## Contents

- **Classes:** [`RobokudoModuleType`](#class-robokudomoduletype) (0 methods), [`ModuleLoader`](#class-moduleloader) (12 methods)

## Classes

### Class `RobokudoModuleType`

**Source:** [`robokudo/src/robokudo/utils/module_loader.py:L46-L96`](../../../../../../robokudo/src/robokudo/utils/module_loader.py#L46-L96) | **Bases:** `enum.Enum` | **Class references:** 10 prod, 0 test

Enumeration of Robokudo module types.

Defines the standard module types and their paths within a ROS package.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ModuleLoader`

**Source:** [`robokudo/src/robokudo/utils/module_loader.py:L99-L337`](../../../../../../robokudo/src/robokudo/utils/module_loader.py#L99-L337) | **Class references:** 10 prod, 22 test

Dynamic module loader for Robokudo components.

Handles loading of various Robokudo module types from ROS packages. Provides path
resolution and module importing functionality.

#### `ModuleLoader.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`robokudo/src/robokudo/utils/module_loader.py:L107-L114`](../../../../../../robokudo/src/robokudo/utils/module_loader.py#L107-L114) (8 LOC)

```python
def __init__(self) -> None
```

**Explanation:** Initialize module loader with logger.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.logger`
- Key calls: `logging.getLogger`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ModuleLoader._load_module`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/module_loader.py:L116-L142`](../../../../../../robokudo/src/robokudo/utils/module_loader.py#L116-L142) (27 LOC)

```python
def _load_module(self, *, ros_pkg_name: str, module_type: RobokudoModuleType, module_name: str) -> ModuleType
```

**Explanation:** Core dynamic plugin importer used across `ModuleLoader` (`spkg=8`) to import or reload a RoboKudo descriptor/component module by `(ros_pkg_name, module_type, module_name)`. Strips any trailing `.py`, builds the dotted import path `f"{ros_pkg_name}.{*module_type.value}.{module_name}"`, and invokes `importlib.reload` if already cached in `sys.modules` or `importlib.import_module` otherwise.

**Contract (Docstring):** Dynamically import a submodule of the 'robokudo' package (or another package).
E.g., 'robokudo.descriptors.analysis_engines.demo'.

**Parameters:**
- `ros_pkg_name`: `str` — Name of ROS package
- `module_type`: `RobokudoModuleType` — Type of module to load
- `module_name`: `str` — Name of module to load

**Returns:** `ModuleType` — Loaded module object

**Implementation Details:**
- Key calls: `self.logger.debug`, `importlib.reload`, `importlib.import_module`, `'.'.join`, `module_name.replace`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (8 sites) (cross-pkg: 0, intra-pkg: 8, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/utils/module_loader.py:159 (ModuleLoader.load_ae)`, `robokudo/src/robokudo/utils/module_loader.py:179 (ModuleLoader.load_annotator)`, `robokudo/src/robokudo/utils/module_loader.py:198 (ModuleLoader.load_camera_config)`, `robokudo/src/robokudo/utils/module_loader.py:221 (ModuleLoader.load_io)`, `robokudo/src/robokudo/utils/module_loader.py:242 (ModuleLoader.load_world_descriptor)`, `robokudo/src/robokudo/utils/module_loader.py:260 (ModuleLoader.load_tree_components)` (+2 more)

#### `ModuleLoader.load_ae`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/module_loader.py:L144-L165`](../../../../../../robokudo/src/robokudo/utils/module_loader.py#L144-L165) (22 LOC)

```python
def load_ae(self, *, ros_pkg_name: str, module_name: str) -> AnalysisEngineInterface
```

**Explanation:** Load an Analysis Engine (AE).

Expects a class `AnalysisEngine` in the loaded module.
        The ROS package must be in the same workspace with path structure:
        `$package_path/src/robokudo_example_package/descriptors/analysis_engines/`

**Parameters:**
- `ros_pkg_name`: `str` — Name of ROS package containing AE
- `module_name`: `str` — Name of analysis engine module

**Returns:** `AnalysisEngineInterface` — Root of loaded analysis engine

**Implementation Details:**
- Key calls: `loaded_module.AnalysisEngine`, `self._load_module`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `robokudo/src/robokudo/scripts/main.py:182 (main)`
- Test references: `test/robokudo_test/test_utils_module_loader.py:28 (TestUtilsModuleLoader.test_load_ae)`, `test/robokudo_test/test_utils_module_loader.py:36 (TestUtilsModuleLoader.test_load_ae_invalid_input)`

#### `ModuleLoader.load_annotator`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`robokudo/src/robokudo/utils/module_loader.py:L167-L182`](../../../../../../robokudo/src/robokudo/utils/module_loader.py#L167-L182) (16 LOC)

```python
def load_annotator(self, *, ros_pkg_name: str, module_name: str) -> ModuleType
```

**Explanation:** Load an annotator module.

You can adjust the returned object as needed.

**Parameters:**
- `ros_pkg_name`: `str` — Name of ROS package containing annotator
- `module_name`: `str` — Name of annotator module

**Returns:** `ModuleType` — The requested module. This is not pointing to an Annotator in this module. It's just the module.

**Implementation Details:**
- Key calls: `self._load_module`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/robokudo_test/test_utils_module_loader.py:42 (TestUtilsModuleLoader.test_load_annotator)`, `test/robokudo_test/test_utils_module_loader.py:52 (TestUtilsModuleLoader.test_load_annotator_invalid_input)`

#### `ModuleLoader.load_camera_config`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`robokudo/src/robokudo/utils/module_loader.py:L184-L208`](../../../../../../robokudo/src/robokudo/utils/module_loader.py#L184-L208) (25 LOC)

```python
def load_camera_config(self, *, ros_pkg_name: str, module_name: str) -> Any
```

**Explanation:** Dynamically loads a camera configuration module from `(ros_pkg_name, module_name)` under `RobokudoModuleType.CameraConfig` via `_load_module`. Scans the loaded module's `__dict__` for the first concrete subclass of `BaseCameraConfig` (excluding `BaseCameraConfig` itself), instantiates and returns it, or returns `None` if no subclass is defined.

**Contract (Docstring):** Load a camera config module.

Expects class `CameraConfig`.

**Parameters:**
- `ros_pkg_name`: `str` — Name of ROS package containing config
- `module_name`: `str` — Name of camera config module

**Returns:** `Any` — Loaded camera configuration

**Implementation Details:**
- Key calls: `loaded_module.__dict__.items`, `isinstance`, `issubclass`, `obj`, `self._load_module`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/robokudo_test/test_utils_module_loader.py:58 (TestUtilsModuleLoader.test_load_camera_config)`, `test/robokudo_test/test_utils_module_loader.py:68 (TestUtilsModuleLoader.test_load_camera_config_invalid_input)`

#### `ModuleLoader.load_io`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`robokudo/src/robokudo/utils/module_loader.py:L211-L225`](../../../../../../robokudo/src/robokudo/utils/module_loader.py#L211-L225) (15 LOC)

```python
def load_io(self, *, ros_pkg_name: str, module_name: str) -> ModuleType
```

**Explanation:** Load an I/O module.

Customize this if there's a specific class to instantiate.

**Parameters:**
- `ros_pkg_name`: `str` — Name of ROS package containing IO module
- `module_name`: `str` — Name of IO module

**Returns:** `ModuleType` — Loaded IO module

**Implementation Details:**
- Key calls: `self._load_module`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/robokudo_test/test_utils_module_loader.py:74 (TestUtilsModuleLoader.test_load_io)`, `test/robokudo_test/test_utils_module_loader.py:84 (TestUtilsModuleLoader.test_load_io_invalid_input)`

#### `ModuleLoader.load_world_descriptor`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/module_loader.py:L227-L246`](../../../../../../robokudo/src/robokudo/utils/module_loader.py#L227-L246) (20 LOC)

```python
def load_world_descriptor(self, *, ros_pkg_name: str, module_name: str) -> BaseWorldDescriptor
```

**Explanation:** Load a WorldDescriptor given the module name and the ros package name.

The path within the package is meant to be:
$package_path/src/PACKAGE_NAME/descriptors/worlds/.

**Parameters:**
- `ros_pkg_name`: `str` — Name of ROS package containing world descriptor
- `module_name`: `str` — Name of world descriptor module

**Returns:** `BaseWorldDescriptor` — Loaded world descriptor

**Implementation Details:**
- Key calls: `loaded_module.WorldDescriptor`, `self._load_module`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 2)
- Intra-package callers: `robokudo/src/robokudo/io/ray_tracing_context.py:177 (RayTracingContextResolver._load_descriptor_world)`
- Test references: `test/robokudo_test/test_utils_module_loader.py:90 (TestUtilsModuleLoader.test_load_world_descriptor)`, `test/robokudo_test/test_utils_module_loader.py:100 (TestUtilsModuleLoader.test_load_world_descriptor_invalid_input)`

#### `ModuleLoader.load_tree_components`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`robokudo/src/robokudo/utils/module_loader.py:L248-L263`](../../../../../../robokudo/src/robokudo/utils/module_loader.py#L248-L263) (16 LOC)

```python
def load_tree_components(self, *, ros_pkg_name: str, module_name: str) -> ModuleType
```

**Explanation:** Load tree components.

If there's a main class, instantiate it here.

**Parameters:**
- `ros_pkg_name`: `str` — Name of ROS package containing components
- `module_name`: `str` — Name of tree components module

**Returns:** `ModuleType` — Loaded tree components module

**Implementation Details:**
- Key calls: `self._load_module`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/robokudo_test/test_utils_module_loader.py:106 (TestUtilsModuleLoader.test_load_tree_components)`, `test/robokudo_test/test_utils_module_loader.py:116 (TestUtilsModuleLoader.test_load_tree_components_invalid_input)`

#### `ModuleLoader.load_types`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`robokudo/src/robokudo/utils/module_loader.py:L265-L277`](../../../../../../robokudo/src/robokudo/utils/module_loader.py#L265-L277) (13 LOC)

```python
def load_types(self, *, ros_pkg_name: str, module_name: str) -> ModuleType
```

**Explanation:** Load a 'types' module, or a class if needed.

**Parameters:**
- `ros_pkg_name`: `str` — Name of ROS package containing types
- `module_name`: `str` — Name of types module

**Returns:** `ModuleType` — Loaded types module

**Implementation Details:**
- Key calls: `self._load_module`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/robokudo_test/test_utils_module_loader.py:122 (TestUtilsModuleLoader.test_load_types)`, `test/robokudo_test/test_utils_module_loader.py:132 (TestUtilsModuleLoader.test_load_types_invalid_input)`

#### `ModuleLoader.load_utils`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`robokudo/src/robokudo/utils/module_loader.py:L279-L291`](../../../../../../robokudo/src/robokudo/utils/module_loader.py#L279-L291) (13 LOC)

```python
def load_utils(self, *, ros_pkg_name: str, module_name: str) -> ModuleType
```

**Explanation:** Load a 'utils' module, or a class if needed.

**Parameters:**
- `ros_pkg_name`: `str` — Name of ROS package containing utilities
- `module_name`: `str` — Name of utility module

**Returns:** `ModuleType` — Loaded utility module

**Implementation Details:**
- Key calls: `self._load_module`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/robokudo_test/test_utils_module_loader.py:138 (TestUtilsModuleLoader.test_load_utils)`, `test/robokudo_test/test_utils_module_loader.py:148 (TestUtilsModuleLoader.test_load_utils_invalid_input)`

#### `ModuleLoader.get_file_paths`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`robokudo/src/robokudo/utils/module_loader.py:L293-L327`](../../../../../../robokudo/src/robokudo/utils/module_loader.py#L293-L327) (35 LOC)

```python
def get_file_paths(self, *, ros_pkg_name: str, module_type: RobokudoModuleType, dir_name: str, file_extension: str | None=None) -> list[str]
```

**Explanation:** Deprecated, unreferenced stub method that previously scanned source directories for package data files. Emits a `warnings.warn` directing callers to use `ament_index_python.packages.get_package_share_directory` or `importlib.resources` and returns an empty list.

**Contract (Docstring):** Get paths to files in module directory.

If you previously used this to read data files from the 'source' folder, you can
either remove it or refactor to read from:
  1) get_package_share_directory('robokudo'), or
  2) standard Python package resources.

If you truly need to load data from the installed package, see:
  - `ament_index_python` (to find share dir)
  - or `importlib.resources`

For now, you might remove this method or keep it if you adapt the logic.

**Parameters:**
- `ros_pkg_name`: `str` — Name of ROS package
- `module_type`: `RobokudoModuleType` — Type of module to search
- `dir_name`: `str` — Name of directory to search
- `file_extension`: `str | None` = `None` — Optional file extension filter

**Returns:** `list[str]` — List of paths to matching files

**Implementation Details:**
- Key calls: `warnings.warn`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ModuleLoader.get_module_path`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/module_loader.py:L330-L337`](../../../../../../robokudo/src/robokudo/utils/module_loader.py#L330-L337) (8 LOC)

```python
@staticmethod
def get_module_path(*, module_name: str) -> Path
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `module_name`: `str` — Name of an importable package.

**Returns:** `Path` — The directory on disk that holds the package's files.

**Implementation Details:**
- Key calls: `as_file`, `Path`, `importlib.resources.files`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/human_and_pose.py:204 (Parameters.__init__)`, `robokudo/src/robokudo/annotators/yolo_annotator.py:120 (Parameters.__init__)`, `robokudo/src/robokudo/scripts/main.py:134 (main)`
