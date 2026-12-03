[Master Index](../../../../README.md) / [Package Guide (`root`)](../../../README.md)

# Module `scripts.cramployer.source_container`

- **Source:** [`scripts/cramployer/source_container.py`](../../../../../../scripts/cramployer/source_container.py) (133 lines)
- **Package / Subpackage:** `root/scripts`
- **Definitions:** 1 classes, 0 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Context manager (`SourceContainer`) that creates a stopped temporary Docker container from `cramployer-base:local` on `__enter__` and unconditionally removes it on `__exit__`. Supports streaming `/opt/ros/overlay_ws/src/.` out of the base image through a `docker cp ... - | tar --extract --no-same-owner` pipeline (`copy_sources`) to seed host ROS sources with host user ownership, and content-comparing image sources against existing host ROS sources via a temporary directory and `SourceTree` (`matches_sources`).

> **Module docstring:** Temporary containers providing the base image's ROS package sources.

## Contents

- **Classes:** [`SourceContainer`](#class-sourcecontainer) (4 methods)

## Classes

### Class `SourceContainer`

**Source:** [`scripts/cramployer/source_container.py:L37-L133`](../../../../../../scripts/cramployer/source_container.py#L37-L133) | **Bases:** `AbstractContextManager[SourceContainerType]`, `Generic[SourceContainerType]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 3 test

Supply base-image sources and remove the temporary container on exit.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `configuration` | `DeploymentSettings` | *(required)* | Host paths and environment for source extraction. |
| `container_name` | `str` | `field(init=False)` | Container created for the current extraction. |

#### `SourceContainer.__enter__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`scripts/cramployer/source_container.py:L51-L64`](../../../../../../scripts/cramployer/source_container.py#L51-L64) (14 LOC)

```python
def __enter__(self: SourceContainerType) -> SourceContainerType
```

**Explanation:** Context-manager entry hook that creates a stopped temporary Docker container from `cramployer-base:local` (`docker create cramployer-base:local bash`), records the returned container ID in `self.container_name`, and returns `self` so `copy_sources` and `matches_sources` can extract `/opt/ros/overlay_ws/src/.` safely with guaranteed cleanup on `__exit__`.

**Contract (Docstring):** Create the temporary source container.

**Returns:** `SourceContainerType`

**Implementation Details:**
- Mutates state: `self.container_name`
- Key calls: `self.configuration.run(arguments=[Executable.DOCKER, DockerArgument.CREATE, DeploymentName.BASE_IMAGE_REFERENCE, Executa`, `self.configuration.run`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `SourceContainer.__exit__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`scripts/cramployer/source_container.py:L66-L78`](../../../../../../scripts/cramployer/source_container.py#L66-L78) (13 LOC)

```python
def __exit__(self, exception_type: type[BaseException] | None, exception: BaseException | None, traceback: TracebackType | None) -> None
```

**Explanation:** Remove the source container after successful or failed extraction.

**Parameters:**
- `exception_type`: `type[BaseException] | None`
- `exception`: `BaseException | None`
- `traceback`: `TracebackType | None`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.configuration.run`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `SourceContainer.copy_sources`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`scripts/cramployer/source_container.py:L80-L119`](../../../../../../scripts/cramployer/source_container.py#L80-L119) (40 LOC)

```python
def copy_sources(self, *, destination: Path | None=None) -> None
```

**Explanation:** Streams the base Docker image's `/opt/ros/overlay_ws/src/.` archive out of the temporary container (`self.container_name`) into either an explicit `destination` directory or `configuration.robot_workspace_sources`. Pipes `docker cp <container>:/opt/ros/overlay_ws/src/. -` stdout directly into `tar --extract --no-same-owner --file - --directory <dest>` so extracted ROS sources are owned by the invoking host user rather than container root; raises `SourceCopyFailed` if `docker cp` exits non-zero.

**Contract (Docstring):** Copy image sources into the destination or configured host source directory.

**Parameters:**
- `destination`: `Path | None` = `None`

**Returns:** `None`

**Implementation Details:**
- Key calls: `SourceCopyFailed`, `subprocess.Popen`, `subprocess.run`, `str`, `archive.wait`
- Raises: `SourceCopyFailed`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within root (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 1)
- Intra-package callers: `scripts/cramployer/source_container.py:127 (SourceContainer.matches_sources)`
- Test references: `test/cramployer_test/test_source_container.py:47 (test_source_container_copies_sources)`

#### `SourceContainer.matches_sources`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`scripts/cramployer/source_container.py:L121-L133`](../../../../../../scripts/cramployer/source_container.py#L121-L133) (13 LOC)

```python
def matches_sources(self) -> bool
```

**Explanation:** Determines whether existing host ROS sources at `self.configuration.robot_workspace_sources` are byte-for-byte identical in content to the base image's ROS source archive. Extracts image sources into a `TemporaryDirectory` via `self.copy_sources(destination=image_sources)` and compares `SourceTree.read_files()` snapshots (SHA-256 digests and symlink targets, ignoring `.git` and `__pycache__`) between both directories. Called by `EnvironmentSetup.prepare_sources` to emit a non-destructive drift warning when preserved host ROS sources diverge from an updated base image.

**Contract (Docstring):** Check whether host sources have the same content as the image sources.

**Returns:** `bool`

**Implementation Details:**
- Key calls: `TemporaryDirectory`, `Path`, `self.copy_sources`, `SourceTree(directory=image_sources).read_files`, `SourceTree`, `SourceTree(directory=self.configuration.robot_workspace_sources).read_files`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `scripts/cramployer/commands.py:201 (EnvironmentSetup.prepare_sources)`
