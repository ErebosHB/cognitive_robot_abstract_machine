[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.utils.file_loader`

- **Source:** [`robokudo/src/robokudo/utils/file_loader.py`](../../../../../../robokudo/src/robokudo/utils/file_loader.py) (95 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Implements `FileLoader` (`get_ros_pkg_path` and `get_path_to_file_in_ros_package`) for resolving ROS 2 package share paths and validating relative asset paths (meshes, configs, datasets) as `pathlib.Path` objects.

> **Module docstring:** File path resolution utilities for RoboKudo.

This module provides utilities for resolving file paths in ROS packages.

:module: file_loader
:synopsis: File path resolution utilities for ROS packages
:moduleauthor: RoboKudo Team

:Dependencies:
    * pathlib
    * rospkg
    * logging

## Contents

- **Classes:** [`FileLoader`](#class-fileloader) (2 methods)

## Classes

### Class `FileLoader`

**Source:** [`robokudo/src/robokudo/utils/file_loader.py:L21-L95`](../../../../../../robokudo/src/robokudo/utils/file_loader.py#L21-L95) | **Class references:** 4 prod, 8 test

File path resolution helper for ROS packages.

This class provides methods for resolving file paths in ROS packages.

:Example:

.. code-block:: python

    pkg_path = FileLoader.get_ros_pkg_path(ros_pkg_name='my_package')
    file_path = FileLoader.get_path_to_file_in_ros_package(
        ros_pkg_name='my_package', relative_path='config/params.yaml'
    )

#### `FileLoader.get_ros_pkg_path`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/file_loader.py:L37-L59`](../../../../../../robokudo/src/robokudo/utils/file_loader.py#L37-L59) (23 LOC)

```python
@staticmethod
def get_ros_pkg_path(*, ros_pkg_name: str) -> Path
```

**Explanation:** Get a Path object to a ROS2 package given the name

Throws OSError if ROS2 package can't be found.

:Example:

.. code-block:: python

    pkg_path = loader.get_ros_pkg_path(ros_pkg_name='my_package')
    assert pkg_path.exists()

**Parameters:**
- `ros_pkg_name`: `str` — name of a ros2 package

**Returns:** `Path` — path object with the ros2 package path

**Implementation Details:**
- Key calls: `Path`, `get_package_share_directory`, `OSError`
- Raises: `OSError` (If ROS package cannot be found)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `robokudo/src/robokudo/utils/file_loader.py:89 (FileLoader.get_path_to_file_in_ros_package)`
- Test references: `test/robokudo_test/test_utils_file_loader.py:18 (TestUtilsFileLoader.test_file_loader_find_robokudo_ros_package)`, `test/robokudo_test/test_utils_file_loader.py:23 (TestUtilsFileLoader.test_file_loader_non_existing_ros_package)`

#### `FileLoader.get_path_to_file_in_ros_package`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/file_loader.py:L62-L95`](../../../../../../robokudo/src/robokudo/utils/file_loader.py#L62-L95) (34 LOC)

```python
@staticmethod
def get_path_to_file_in_ros_package(*, ros_pkg_name: str, relative_path: str) -> Path
```

**Explanation:** Resolves a relative asset path inside a ROS 2 package share directory to a verified `pathlib.Path`. Looks up the package root via `FileLoader.get_ros_pkg_path(ros_pkg_name=ros_pkg_name)`, joins `relative_path` (which must not start with `/`), and raises `OSError` if the resulting file or directory does not exist.

**Contract (Docstring):** Get a Path object to a given the filename inside a ROS package. Please note, that relative_path should NOT
start with '/', because then it would be considered as an absolute path from pathlib.Path.joinpath()

Throws OSError if ROS package can't be found or relative_path in ROS package doesn't exist.

:Example:

.. code-block:: python

    file_path = loader.get_path_to_file_in_ros_package(
        ros_pkg_name='my_package', relative_path='config/params.yaml'
    )
    assert file_path.exists()

> **Note:**
    The relative_path should NOT start with '/' to avoid being treated
    as an absolute path by pathlib.Path.joinpath()

**Parameters:**
- `ros_pkg_name`: `str` — name of a ros package
- `relative_path`: `str` — the filename of the desired file, relative to the path of ros_pkg_name

**Returns:** `Path` — path object to the desired file relative the ros package

**Implementation Details:**
- Key calls: `full_path.exists`, `OSError`, `ros_pkg_path.joinpath`, `FileLoader.get_ros_pkg_path`
- Raises: `OSError` (If package or file cannot be found)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 3)
- Intra-package callers: `robokudo/src/robokudo/annotators/icp_pose_refinement.py:126 (ICPPoseRefinementAnnotator.get_model_path)`, `robokudo/src/robokudo/annotators/yolo_annotator.py:218 (Parameters.file_in_ros_package)`
- Test references: `test/robokudo_test/test_utils_file_loader.py:28 (TestUtilsFileLoader.test_file_loader_find_file_in_robokudo_ros_package)`, `test/robokudo_test/test_utils_file_loader.py:35 (TestUtilsFileLoader.test_file_loader_existing_file_in_non_existing_ros_package)`, `test/robokudo_test/test_utils_file_loader.py:43 (TestUtilsFileLoader.test_file_loader_non_existing_file_in_existing_ros_package)`
