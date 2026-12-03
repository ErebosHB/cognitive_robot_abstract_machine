[Master Index](../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../README.md)

# Module `semantic_digital_twin.utils`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/utils.py`](../../../../../semantic_digital_twin/src/semantic_digital_twin/utils.py) (172 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 4 classes, 7 top-level functions, 10 total functions/methods (7 active, 2 test-only, 1 unreferenced)

## Overview

Provides low-level runtime utilities including the `suppress_stdout_stderr` file-descriptor context manager, `hacky_urdf_parser_fix` XML stripper, and optional dependency probes (`bpy_installed`, `rclpy_installed`).

## Contents

- **Top-Level Functions:** [`create_cache_dir`](#create_cache_dir), [`hacky_urdf_parser_fix`](#hacky_urdf_parser_fix), [`robot_name_from_urdf_string`](#robot_name_from_urdf_string), [`bpy_installed`](#bpy_installed), [`rclpy_installed`](#rclpy_installed), [`type_string_to_type`](#type_string_to_type), [`camel_case_split`](#camel_case_split)
- **Classes:** [`suppress_stdout_stderr`](#class-suppress_stdout_stderr) (3 methods), [`MockedNodeClass`](#class-mockednodeclass) (0 methods), [`MockedNodeModule`](#class-mockednodemodule) (0 methods), [`MockedRCLPY`](#class-mockedrclpy) (0 methods)

## Top-Level Functions

### `create_cache_dir`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/utils.py:L18-L30`](../../../../../semantic_digital_twin/src/semantic_digital_twin/utils.py#L18-L30) (13 LOC)

```python
def create_cache_dir(folder_name: str) -> Path
```

**Explanation:** Returns a directory inside the user's cache that downloaded and generated data can be
kept in, creating it if it does not exist yet.

**Parameters:**
- `folder_name`: `str` — The name of the directory inside the package's cache.

**Returns:** `Path` — The path of the directory.

**Implementation Details:**
- Key calls: `cache_dir.mkdir`, `Path`, `user_cache_dir`, `__package__.split`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (8 sites) (cross-pkg: 0, intra-pkg: 8, dynamic: 0, tests: 2)
- Intra-package callers: `semantic_digital_twin/scripts/benchmark_mesh_decomposers.py:50 (main)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/dataset_server.py:97 (DatasetServer)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/command_line.py:91 (PartFindingCommandLine)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py:64 (PartFindingCache)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py:46 (<module>)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py:47 (<module>)` (+2 more)
- Test references: `test/semantic_digital_twin_test/test_adapters/test_dataset_server.py:288 (TestServerIsDescribedByTheEnvironment.test_cache_defaults_to_the_directory_the_package_downloads_into)`, `test/semantic_digital_twin_test/test_collision_checking/test_giskard_bullet_wrapper.py:48 (cache_dir)`

### `hacky_urdf_parser_fix`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/utils.py:L67-L82`](../../../../../semantic_digital_twin/src/semantic_digital_twin/utils.py#L67-L82) (16 LOC)

```python
def hacky_urdf_parser_fix(urdf: str, blacklist: tuple[str]=('transmission', 'gazebo')) -> str
```

**Explanation:** Parses a URDF XML string with `xml.etree.ElementTree`, removes all elements matching any tag in `blacklist` (default `("transmission", "gazebo")`), and serializes the cleaned XML back to a Unicode string.

**Parameters:**
- `urdf`: `str`
- `blacklist`: `tuple[str]` = `('transmission', 'gazebo')`

**Returns:** `str`

**Implementation Details:**
- Key calls: `ET.tostring`, `root.findall`, `root.find`, `parent.remove`, `ET.fromstring`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/urdf.py:161 (URDFParser.__post_init__)`

### `robot_name_from_urdf_string`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/utils.py:L85-L91`](../../../../../semantic_digital_twin/src/semantic_digital_twin/utils.py#L85-L91) (7 LOC)

```python
def robot_name_from_urdf_string(urdf_string: str) -> str
```

**Explanation:** Returns the name defined in the robot tag, e.g., 'pr2' from <robot name="pr2"> ... </robot>.

**Parameters:**
- `urdf_string`: `str` — URDF string

**Returns:** `str` — Extracted name

**Implementation Details:**
- Key calls: `urdf_string.split('robot name="')[1].split`, `urdf_string.split`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/urdf.py:164 (URDFParser.__post_init__)`

### `bpy_installed`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/utils.py:L94-L100`](../../../../../semantic_digital_twin/src/semantic_digital_twin/utils.py#L94-L100) (7 LOC)

```python
def bpy_installed() -> bool
```

**Explanation:** Unreferenced availability probe that attempts `import bpy`, returning `True` if Blender's Python API is importable and `False` on `ImportError`.

**Returns:** `bool`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `rclpy_installed`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/utils.py:L103-L109`](../../../../../semantic_digital_twin/src/semantic_digital_twin/utils.py#L103-L109) (7 LOC)

```python
def rclpy_installed() -> bool
```

**Explanation:** Test-only availability probe that attempts `import rclpy`, returning `True` if ROS 2 Python bindings are importable and `False` on `ImportError`.

**Returns:** `bool`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/conftest.py:1182 (rclpy_node)`, `test/semantic_digital_twin_test/test_ros/conftest.py:22 (pytest_ignore_collect)`

### `type_string_to_type`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/utils.py:L112-L121`](../../../../../semantic_digital_twin/src/semantic_digital_twin/utils.py#L112-L121) (10 LOC)

```python
def type_string_to_type(type_string: str) -> type
```

**Explanation:** Convert a string representation of a type to the actual type.

**Parameters:**
- `type_string`: `str` — The string representation of the type, e.g., 'module.submodule.ClassName'.

**Returns:** `type` — The actual type.

**Implementation Details:**
- Key calls: `getattr`, `importlib.import_module`, `type_string.rsplit`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/semantic_digital_twin_test/test_utils.py:12 (test_type_string_to_string)`

### `camel_case_split`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/utils.py:L124-L136`](../../../../../semantic_digital_twin/src/semantic_digital_twin/utils.py#L124-L136) (13 LOC)

```python
def camel_case_split(word: str) -> list[str]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `word`: `str` — The word to split

**Returns:** `list[str]` — A set of strings where each string is a camel case split of the original word

**Implementation Details:**
- Key calls: `result.append`, `enumerate`, `c.isupper`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py:176 (_category_from_class_name)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/semantics.py:136 (_tokenize_category)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:763 (SemanticAnnotation.class_name_tokens)`

## Classes

### Class `suppress_stdout_stderr`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/utils.py:L33-L64`](../../../../../semantic_digital_twin/src/semantic_digital_twin/utils.py#L33-L64) | **Bases:** `object` | **Class references:** 4 prod, 0 test

A context manager for doing a "deep suppression" of stdout and stderr in
Python, i.e. will suppress all prints, even if the print originates in a
compiled C/Fortran sub-function.

This will not suppress raised exceptions, since exceptions are printed
to stderr just before a script exits, and after the context manager has
exited (at least, I think that is why it lets exceptions through).
Copied from https://stackoverflow.com/questions/11130156/suppress-stdout-stderr-print-from-python-functions

#### `suppress_stdout_stderr.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/utils.py:L45-L49`](../../../../../semantic_digital_twin/src/semantic_digital_twin/utils.py#L45-L49) (5 LOC)

```python
def __init__(self)
```

**Explanation:** Opens two `os.devnull` file descriptors (`self.null_fds`) and duplicates the current process stdout (1) and stderr (2) descriptors (`self.save_fds`) so they can be restored on context exit.

**Implementation Details:**
- Mutates state: `self.null_fds`, `self.save_fds`
- Key calls: `os.dup`, `os.open`, `range`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `suppress_stdout_stderr.__enter__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/utils.py:L51-L55`](../../../../../semantic_digital_twin/src/semantic_digital_twin/utils.py#L51-L55) (5 LOC)

```python
def __enter__(self)
```

**Explanation:** Redirects C-level stderr (fd 2) to `/dev/null` via `os.dup2(self.null_fds[1], 2)` (leaving stdout untouched) to silence noisy native library output such as URDF/VHACD/CoACD warnings.

**Implementation Details:**
- Key calls: `os.dup2`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `suppress_stdout_stderr.__exit__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/utils.py:L57-L64`](../../../../../semantic_digital_twin/src/semantic_digital_twin/utils.py#L57-L64) (8 LOC)

```python
def __exit__(self, *_)
```

**Explanation:** Restores the original stderr file descriptor via `os.dup2(self.save_fds[1], 2)` and closes all four duplicated and `/dev/null` descriptors to prevent fd leaks.

**Parameters:**
- `*_`

**Implementation Details:**
- Key calls: `os.close`, `os.dup2`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `MockedNodeClass`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/utils.py:L140-L145`](../../../../../semantic_digital_twin/src/semantic_digital_twin/utils.py#L140-L145) | **Bases:** `MockedClass` | **Decorators:** `@dataclass` | **Class references:** 4 prod, 0 test

Mocked class for Node in rclpy

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MockedNodeModule`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/utils.py:L149-L157`](../../../../../semantic_digital_twin/src/semantic_digital_twin/utils.py#L149-L157) | **Bases:** `MockedModule` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

Mocked module for rclpy.node.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `Node` | `type[MockedNodeClass]` | `MockedNodeClass` | A mocked Node class. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MockedRCLPY`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/utils.py:L161-L166`](../../../../../semantic_digital_twin/src/semantic_digital_twin/utils.py#L161-L166) | **Bases:** `MockedModule` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

Mocked module for rclpy.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `node` | `ClassVar[MockedNodeModule]` | `MockedNodeModule()` |  |

*No methods defined directly on this class (pure data/enum/marker class).*
