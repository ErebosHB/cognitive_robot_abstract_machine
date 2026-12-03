[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.adapters.package_resolver`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py) (330 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 11 classes, 0 top-level functions, 21 total functions/methods (21 active, 0 test-only, 0 unreferenced)

## Overview

Implements composable URI/path resolution (`CompositePathResolver`, `PackageUriResolver`, `ModelUriResolver`, `FileUriResolver`, `SearchPathFileResolver`, and ROS/Ament package locators) used across parsers, `robokudo`, and `experiments`.

## Contents

- **Classes:** [`PackageLocator`](#class-packagelocator) (1 methods), [`AmentPackageLocator`](#class-amentpackagelocator) (1 methods), [`ROSPackagePathLocator`](#class-rospackagepathlocator) (1 methods), [`PrefixPathPackageLocator`](#class-prefixpathpackagelocator) (4 methods), [`ROSPackageLocator`](#class-rospackagelocator) (1 methods), [`PathResolver`](#class-pathresolver) (2 methods), [`PackageUriResolver`](#class-packageuriresolver) (2 methods), [`FileUriResolver`](#class-fileuriresolver) (2 methods), [`SearchPathFileResolver`](#class-searchpathfileresolver) (2 methods), [`ModelUriResolver`](#class-modeluriresolver) (3 methods), [`CompositePathResolver`](#class-compositepathresolver) (2 methods)

## Classes

### Class `PackageLocator`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py:L16-L25`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py#L16-L25) | **Bases:** `ABC` | **Class references:** 6 prod, 0 test

Abstract base class for package locators.

#### `PackageLocator.resolve`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py:L22-L25`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py#L22-L25) (4 LOC)

```python
@abstractmethod
def resolve(self, package_name: str) -> str
```

**Explanation:** Resolves a package name to its local filesystem path.

**Parameters:**
- `package_name`: `str`

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.adapters.package_resolver.AmentPackageLocator.resolve`, `semantic_digital_twin.adapters.package_resolver.ROSPackagePathLocator.resolve`, `semantic_digital_twin.adapters.package_resolver.PrefixPathPackageLocator.resolve`, `semantic_digital_twin.adapters.package_resolver.ROSPackageLocator.resolve`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py:185 (PackageUriResolver.resolve)`

### Class `AmentPackageLocator`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py:L29-L42`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py#L29-L42) | **Bases:** `PackageLocator` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

Resolves packages using ament.

#### `AmentPackageLocator.resolve`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py:L34-L42`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py#L34-L42) (9 LOC)

```python
def resolve(self, package_name: str) -> str
```

**Explanation (Inherited from `semantic_digital_twin.adapters.package_resolver.PackageLocator.resolve`):** Resolves a package name to its local filesystem path.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `package_name`: `str`

**Returns:** `str` — Returns `get_package_share_directory(package_name)`.

**Implementation Details:**
- Key calls: `get_package_share_directory`, `PackageResolutionError`
- Raises: `PackageResolutionError`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.package_resolver.PackageLocator.resolve) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.package_resolver.PackageLocator.resolve`

### Class `ROSPackagePathLocator`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py:L46-L60`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py#L46-L60) | **Bases:** `PackageLocator` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

Resolves packages using ROS_PACKAGE_PATH.

#### `ROSPackagePathLocator.resolve`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py:L51-L60`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py#L51-L60) (10 LOC)

```python
def resolve(self, package_name: str) -> str
```

**Explanation (Inherited from `semantic_digital_twin.adapters.package_resolver.PackageLocator.resolve`):** Resolves a package name to its local filesystem path.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `package_name`: `str`

**Returns:** `str` — Returns `candidate`.

**Implementation Details:**
- Key calls: `PackageResolutionError`, `os.environ.get('ROS_PACKAGE_PATH', '').split`, `os.environ.get`, `os.path.join`, `os.path.isdir`, `root.endswith`
- Raises: `PackageResolutionError`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.package_resolver.PackageLocator.resolve) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.package_resolver.PackageLocator.resolve`

### Class `PrefixPathPackageLocator`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py:L64-L121`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py#L64-L121) | **Bases:** `PackageLocator` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 8 test

Resolves packages by searching install prefixes directly on disk, without any ROS
tooling installed.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `additional_prefixes` | `list[str]` | `field(default_factory=list)` | Extra install prefixes to search before the environment and workspace prefixes. |

#### `PrefixPathPackageLocator._environment_prefixes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py:L75-L84`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py#L75-L84) (10 LOC)

```python
def _environment_prefixes(self) -> list[str]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[str]` — Prefixes named by `AMENT_PREFIX_PATH` and `CMAKE_PREFIX_PATH`.

**Implementation Details:**
- Key calls: `os.environ.get(variable, '').split`, `os.environ.get`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py:104 (PrefixPathPackageLocator.search_prefixes)`

#### `PrefixPathPackageLocator._workspace_prefixes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py:L86-L96`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py#L86-L96) (11 LOC)

```python
def _workspace_prefixes(self) -> list[str]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[str]` — Install directories of common workspace layouts under the home directory and `/opt/ros`.

**Implementation Details:**
- Key calls: `glob.glob`, `os.path.join`, `os.path.expanduser`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py:105 (PrefixPathPackageLocator.search_prefixes)`

#### `PrefixPathPackageLocator.search_prefixes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py:L98-L106`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py#L98-L106) (9 LOC)

```python
def search_prefixes(self) -> list[str]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[str]` — Every install prefix searched, in order of precedence.

**Implementation Details:**
- Key calls: `self._environment_prefixes`, `self._workspace_prefixes`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py:109 (PrefixPathPackageLocator.resolve)`

#### `PrefixPathPackageLocator.resolve`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py:L108-L121`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py#L108-L121) (14 LOC)

```python
def resolve(self, package_name: str) -> str
```

**Explanation (Inherited from `semantic_digital_twin.adapters.package_resolver.PackageLocator.resolve`):** Resolves a package name to its local filesystem path.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `package_name`: `str`

**Returns:** `str` — Returns `candidate`.

**Implementation Details:**
- Key calls: `PackageResolutionError`, `len`, `os.path.join`, `os.path.isdir`, `self.search_prefixes`
- Raises: `PackageResolutionError`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.package_resolver.PackageLocator.resolve) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 7)
- Overrides: `semantic_digital_twin.adapters.package_resolver.PackageLocator.resolve`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_package_resolver.py:40 (TestPrefixPathPackageLocator.test_resolves_package_directory_from_ament_prefix_path)`, `test/semantic_digital_twin_test/test_adapters/test_package_resolver.py:52 (TestPrefixPathPackageLocator.test_resolves_package_directory_from_cmake_prefix_path)`, `test/semantic_digital_twin_test/test_adapters/test_package_resolver.py:62 (TestPrefixPathPackageLocator.test_resolves_merged_install_share_layout)`, `test/semantic_digital_twin_test/test_adapters/test_package_resolver.py:72 (TestPrefixPathPackageLocator.test_resolves_bare_package_directory)`, `test/semantic_digital_twin_test/test_adapters/test_package_resolver.py:86 (TestPrefixPathPackageLocator.test_resolves_against_workspace_glob_under_home_directory)` (+2 more)

### Class `ROSPackageLocator`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py:L125-L147`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py#L125-L147) | **Bases:** `PackageLocator` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 2 test

Tries multiple package locators in order.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `locators` | `list[PackageLocator]` | `field(default_factory=lambda: [AmentPackageLocator(), ROSPackagePathLocator(), PrefixPathPackageLocator()])` |  |

#### `ROSPackageLocator.resolve`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py:L138-L147`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py#L138-L147) (10 LOC)

```python
def resolve(self, package_name: str) -> str
```

**Explanation (Inherited from `semantic_digital_twin.adapters.package_resolver.PackageLocator.resolve`):** Resolves a package name to its local filesystem path.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `package_name`: `str`

**Returns:** `str` — Returns `locator.resolve(package_name)`.

**Implementation Details:**
- Key calls: `PackageResolutionError`, `'; '.join`, `locator.resolve`, `errors.append`, `str`
- Raises: `PackageResolutionError`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.package_resolver.PackageLocator.resolve) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `semantic_digital_twin.adapters.package_resolver.PackageLocator.resolve`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_package_resolver.py:140 (TestROSPackageLocatorDefaultChain.test_default_chain_resolves_via_prefix_path_locator)`

### Class `PathResolver`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py:L150-L165`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py#L150-L165) | **Bases:** `ABC` | **Class references:** 23 prod, 2 test

Abstract base class for path resolvers.

#### `PathResolver.supports`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py:L156-L159`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py#L156-L159) (4 LOC)

```python
@abstractmethod
def supports(self, uri: str) -> bool
```

**Explanation:** Checks if the URI is supported by this resolver.

**Parameters:**
- `uri`: `str`

**Returns:** `bool`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 0)
- Overridden by: `semantic_digital_twin.adapters.dataset_server.DatasetServer.supports`, `semantic_digital_twin.adapters.package_resolver.PackageUriResolver.supports`, `semantic_digital_twin.adapters.package_resolver.FileUriResolver.supports`, `semantic_digital_twin.adapters.package_resolver.SearchPathFileResolver.supports`, `semantic_digital_twin.adapters.package_resolver.ModelUriResolver.supports`, `semantic_digital_twin.adapters.package_resolver.CompositePathResolver.supports`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py:315 (CompositePathResolver.supports)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py:323 (CompositePathResolver.resolve)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/mesh_file_storage.py:57 (MeshFileSources.resolve)`

#### `PathResolver.resolve`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py:L162-L165`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py#L162-L165) (4 LOC)

```python
@abstractmethod
def resolve(self, uri: str) -> str
```

**Explanation:** Resolves a URI to an absolute local file path.

**Parameters:**
- `uri`: `str`

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.adapters.dataset_server.DatasetServer.resolve`, `semantic_digital_twin.adapters.package_resolver.PackageUriResolver.resolve`, `semantic_digital_twin.adapters.package_resolver.FileUriResolver.resolve`, `semantic_digital_twin.adapters.package_resolver.SearchPathFileResolver.resolve`, `semantic_digital_twin.adapters.package_resolver.ModelUriResolver.resolve`, `semantic_digital_twin.adapters.package_resolver.CompositePathResolver.resolve`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:394 (GazeboParser.load_model_element)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:701 (GazeboParser.parse_geometry)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/urdf.py:183 (URDFParser.from_file)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/urdf.py:460 (URDFParser.parse_geometry)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:563 (USDStageParser.from_file)`

### Class `PackageUriResolver`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py:L169-L186`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py#L169-L186) | **Bases:** `PathResolver` | **Decorators:** `@dataclass` | **Class references:** 15 prod, 18 test

Resolves package:// URIs.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `locator` | `PackageLocator` | `field(default_factory=ROSPackageLocator)` |  |

#### `PackageUriResolver.supports`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py:L176-L177`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py#L176-L177) (2 LOC)

```python
def supports(self, uri: str) -> bool
```

**Explanation (Inherited from `semantic_digital_twin.adapters.package_resolver.PathResolver.supports`):** Checks if the URI is supported by this resolver.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `uri`: `str`

**Returns:** `bool` — Returns `uri.startswith('package://')`.

**Implementation Details:**
- Key calls: `uri.startswith`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 3, tests: 0)
- Overrides: `semantic_digital_twin.adapters.package_resolver.PathResolver.supports`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py:122 (MJCFParser.__post_init__)`

#### `PackageUriResolver.resolve`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py:L179-L186`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py#L179-L186) (8 LOC)

```python
def resolve(self, uri: str) -> str
```

**Explanation:** Resolves a `package://<pkg>/<relative_path>` URI to a local filesystem path by stripping the `package://` scheme, splitting the package name and optional relative subpath, resolving the package root via `self.locator.resolve(package_name)`, and joining the two. Used cross-package by `experiments` and `robokudo`.

**Inherited Contract (`semantic_digital_twin.adapters.package_resolver.PathResolver.resolve`):** Resolves a URI to an absolute local file path.

**Parameters:**
- `uri`: `str`

**Returns:** `str`

**Implementation Details:**
- Key calls: `os.path.join`, `self.locator.resolve`, `rest.split`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 3, dynamic: 0, tests: 9)
- Overrides: `semantic_digital_twin.adapters.package_resolver.PathResolver.resolve`
- Cross-package callers: `experiments/src/experiments/graph_of_convex_sets_experiments.py:717 (main)`, `robokudo/src/robokudo/descriptors/worlds/world_iai_kitchen20.py:30 (WorldDescriptor.__init__)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py:123 (MJCFParser.__post_init__)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py:130 (MJCFParser.__post_init__)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros2_to_semdt_converters.py:261 (MeshMarkerToSemDTConverter.local_filename_of)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_launcher_robot_description.py:79 (published_robot_description)`, `test/semantic_digital_twin_test/conftest.py:131 (mesh_package_installer)`, `test/semantic_digital_twin_test/test_adapters/test_mjcf.py:475 (test_a_mesh_file_named_by_a_package_uri_is_read_from_that_package)`, `test/semantic_digital_twin_test/test_adapters/test_package_resolver.py:158 (TestROSPackageLocatorDefaultChain.test_package_uri_resolver_resolves_a_file_via_prefix_path)`, `test/semantic_digital_twin_test/test_adapters/test_stl.py:65 (test_a_mesh_named_by_a_package_uri_is_read_from_that_package)` (+4 more)

### Class `FileUriResolver`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py:L190-L215`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py#L190-L215) | **Bases:** `PathResolver` | **Decorators:** `@dataclass` | **Class references:** 9 prod, 6 test

Resolves file:// URIs and plain filesystem paths.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `base_directory` | `str \| None` | `None` | The base directory to resolve relative paths from. |

#### `FileUriResolver.supports`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py:L200-L201`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py#L200-L201) (2 LOC)

```python
def supports(self, uri: str) -> bool
```

**Explanation (Inherited from `semantic_digital_twin.adapters.package_resolver.PathResolver.supports`):** Checks if the URI is supported by this resolver.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `uri`: `str`

**Returns:** `bool` — Returns `uri.startswith('file://') or uri.startswith('/') or '://' not in uri`.

**Implementation Details:**
- Key calls: `uri.startswith`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 1)
- Overrides: `semantic_digital_twin.adapters.package_resolver.PathResolver.supports`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py:315 (CompositePathResolver.supports)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py:323 (CompositePathResolver.resolve)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_dataset_server.py:200 (TestOnlyReferencesBelowTheRootAreClaimed.test_path_outside_the_root_is_not_claimed)`

#### `FileUriResolver.resolve`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py:L203-L215`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py#L203-L215) (13 LOC)

```python
def resolve(self, uri: str) -> str
```

**Explanation (Inherited from `semantic_digital_twin.adapters.package_resolver.PathResolver.resolve`):** Resolves a URI to an absolute local file path.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `uri`: `str`

**Returns:** `str` — Returns `os.path.abspath(path)`.

**Implementation Details:**
- Key calls: `os.path.abspath`, `os.path.isabs`, `os.path.join`, `uri.startswith`, `len`, `uri.replace`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.package_resolver.PathResolver.resolve) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.package_resolver.PathResolver.resolve`

### Class `SearchPathFileResolver`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py:L219-L250`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py#L219-L250) | **Bases:** `PathResolver` | **Decorators:** `@dataclass` | **Class references:** 4 prod, 2 test

Resolves relative paths and relative `file://` URIs against several root
directories, returning the first root that holds the file.

Descriptions that are meant to be read with a resource search path state their
relative paths from the root of the package rather than from the file that contains
them, so the root has to be searched for.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `root_directories` | `list[str]` | `field(default_factory=list)` | The directories that relative paths are resolved against, in order of precedence. |

#### `SearchPathFileResolver.supports`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py:L234-L235`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py#L234-L235) (2 LOC)

```python
def supports(self, uri: str) -> bool
```

**Explanation (Inherited from `semantic_digital_twin.adapters.package_resolver.PathResolver.supports`):** Checks if the URI is supported by this resolver.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `uri`: `str`

**Returns:** `bool` — Returns `uri.startswith('file://') or '://' not in uri`.

**Implementation Details:**
- Key calls: `uri.startswith`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `semantic_digital_twin.adapters.package_resolver.PathResolver.supports`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py:315 (CompositePathResolver.supports)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py:323 (CompositePathResolver.resolve)`

#### `SearchPathFileResolver.resolve`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py:L237-L250`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py#L237-L250) (14 LOC)

```python
def resolve(self, uri: str) -> str
```

**Explanation (Inherited from `semantic_digital_twin.adapters.package_resolver.PathResolver.resolve`):** Resolves a URI to an absolute local file path.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `uri`: `str`

**Returns:** `str`

**Implementation Details:**
- Key calls: `PathResolutionError`, `', '.join`, `os.path.join`, `os.path.exists`, `os.path.abspath`, `os.path.isabs`, `uri.startswith`, `len`
- Raises: `PathResolutionError`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.package_resolver.PathResolver.resolve) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.package_resolver.PathResolver.resolve`

### Class `ModelUriResolver`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py:L254-L295`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py#L254-L295) | **Bases:** `PathResolver` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 7 test

Resolves `model://` URIs against Gazebo model directories.

A bare `model://NAME` resolves to the model's directory. Interpreting the
`model.config` inside that directory is left to the format parser.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `model_directories` | `list[str]` | `field(default_factory=list)` | Directories that are searched for models before the environment is consulted. |

#### `ModelUriResolver.supports`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py:L267-L268`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py#L267-L268) (2 LOC)

```python
def supports(self, uri: str) -> bool
```

**Explanation (Inherited from `semantic_digital_twin.adapters.package_resolver.PathResolver.supports`):** Checks if the URI is supported by this resolver.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `uri`: `str`

**Returns:** `bool` — Returns `uri.startswith('model://')`.

**Implementation Details:**
- Key calls: `uri.startswith`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 3)
- Overrides: `semantic_digital_twin.adapters.package_resolver.PathResolver.supports`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py:315 (CompositePathResolver.supports)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py:323 (CompositePathResolver.resolve)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_gazebo.py:138 (TestModelUriResolution.test_supports_only_model_uris)`, `test/semantic_digital_twin_test/test_adapters/test_gazebo.py:139 (TestModelUriResolution.test_supports_only_model_uris)`, `test/semantic_digital_twin_test/test_adapters/test_gazebo.py:140 (TestModelUriResolution.test_supports_only_model_uris)`

#### `ModelUriResolver.search_directories`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py:L270-L280`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py#L270-L280) (11 LOC)

```python
def search_directories(self) -> list[str]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[str]` — All directories searched for models, in order of precedence.

**Implementation Details:**
- Key calls: `os.path.join`, `os.path.expanduser`, `os.environ.get('GAZEBO_MODEL_PATH', '').split`, `os.environ.get`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py:285 (ModelUriResolver.resolve)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_gazebo.py:134 (TestModelUriResolution.test_explicit_directory_precedes_environment)`

#### `ModelUriResolver.resolve`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py:L282-L295`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py#L282-L295) (14 LOC)

```python
def resolve(self, uri: str) -> str
```

**Explanation (Inherited from `semantic_digital_twin.adapters.package_resolver.PathResolver.resolve`):** Resolves a URI to an absolute local file path.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `uri`: `str`

**Returns:** `str` — Returns `os.path.abspath(os.path.join(model_directory, relative_path))`.

**Implementation Details:**
- Key calls: `PathResolutionError`, `', '.join`, `os.path.join`, `os.path.isdir`, `os.path.abspath`, `self.search_directories`, `rest.partition`, `len`
- Raises: `PathResolutionError`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.package_resolver.PathResolver.resolve) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Overrides: `semantic_digital_twin.adapters.package_resolver.PathResolver.resolve`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_gazebo.py:114 (TestModelUriResolution.test_resolves_against_explicit_directory)`, `test/semantic_digital_twin_test/test_adapters/test_gazebo.py:120 (TestModelUriResolution.test_resolves_path_inside_model)`, `test/semantic_digital_twin_test/test_adapters/test_gazebo.py:127 (TestModelUriResolution.test_resolves_against_environment)`, `test/semantic_digital_twin_test/test_adapters/test_gazebo.py:146 (TestModelUriResolution.test_error_lists_searched_directories)`

### Class `CompositePathResolver`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py:L299-L330`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py#L299-L330) | **Bases:** `PathResolver` | **Decorators:** `@dataclass` | **Class references:** 18 prod, 7 test

Tries multiple path resolvers in order.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `resolvers` | `list[PathResolver]` | `field(default_factory=lambda: [FileUriResolver(), PackageUriResolver()])` |  |

#### `CompositePathResolver.supports`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py:L311-L315`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py#L311-L315) (5 LOC)

```python
def supports(self, uri: str) -> bool
```

**Explanation:** Checks if the URI is supported by any of the resolvers.

**Parameters:**
- `uri`: `str`

**Returns:** `bool` — Returns `any((resolver.supports(uri) for resolver in self.resolvers))`.

**Implementation Details:**
- Key calls: `any`, `resolver.supports`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Overrides: `semantic_digital_twin.adapters.package_resolver.PathResolver.supports`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py:323 (CompositePathResolver.resolve)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_dataset_server.py:200 (TestOnlyReferencesBelowTheRootAreClaimed.test_path_outside_the_root_is_not_claimed)`

#### `CompositePathResolver.resolve`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py:L317-L330`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/package_resolver.py#L317-L330) (14 LOC)

```python
def resolve(self, uri: str) -> str
```

**Explanation:** Iterates through `self.resolvers` in order, invoking `resolve(uri)` on each resolver where `supports(uri)` is true and returning the first successful local path. If every matching resolver raises `ParsingError` (or none match), it raises `PathResolutionError` aggregating all error details.

**Contract (Docstring):** Resolves a URI to an absolute local file path.

**Parameters:**
- `uri`: `str`

**Returns:** `str`

**Implementation Details:**
- Key calls: `PathResolutionError`, `'; '.join`, `resolver.supports`, `resolver.resolve`, `errors.append`, `str`
- Raises: `PathResolutionError`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 3, dynamic: 0, tests: 3)
- Overrides: `semantic_digital_twin.adapters.package_resolver.PathResolver.resolve`
- Cross-package callers: `coraplex/demos/coraplex_bullet_world_demo/demo.py:92 (SceneFile.path)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/urdf.py:219 (URDFParser.from_xacro)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/apartment_environment.py:71 (ApartmentEnvironment.mesh_path)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:1334 (AbstractRobot.is_description_installed)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_dataset_server.py:212 (TestOnlyReferencesBelowTheRootAreClaimed.test_local_path_falls_through_to_the_file_resolver)`, `test/semantic_digital_twin_test/test_adapters/test_gazebo.py:156 (TestModelUriResolution.test_inferred_from_world_file_location)`, `test/semantic_digital_twin_test/test_robots/test_pose_facing.py:88 (description_is_available)`
