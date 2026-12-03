[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.world_description.mesh_file_storage`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/mesh_file_storage.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/mesh_file_storage.py) (191 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 4 classes, 0 top-level functions, 9 total functions/methods (9 active, 0 test-only, 0 unreferenced)

## Overview

Manages process-scoped temporary directories (`MeshFileStorage`) for exported meshes with `atexit` cleanup and dead-process orphan pruning via `RunningProcessLiveness`, plus pluggable `MeshFileSources` resolution.

> **Module docstring:** Where mesh files are read from and where generated mesh files are written to.

## Contents

- **Classes:** [`MeshFileSources`](#class-meshfilesources) (2 methods), [`ProcessLiveness`](#class-processliveness) (1 methods), [`RunningProcessLiveness`](#class-runningprocessliveness) (1 methods), [`MeshFileStorage`](#class-meshfilestorage) (5 methods)

## Classes

### Class `MeshFileSources`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/mesh_file_storage.py:L28-L59`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/mesh_file_storage.py#L28-L59) | **Decorators:** `@dataclass` | **Class references:** 2 prod, 6 test

The sources this process reads mesh files from. Each source claims the mesh
references it recognises and answers with a readable local path, so a reference to
a file held elsewhere becomes a path every consumer of a mesh can open.

> **Note:** A reference no source claims is answered with itself, which is what makes
    a process that reads only local files behave as though this did not exist.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `sources` | `list[PathResolver]` | `field(default_factory=lambda: [PackageUriResolver()])` | The sources consulted, in order of precedence. |

#### `MeshFileSources.use`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/mesh_file_storage.py:L43-L49`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/mesh_file_storage.py#L43-L49) (7 LOC)

```python
def use(self, source: PathResolver) -> None
```

**Explanation:** Register a source, ahead of those registered before it.

**Parameters:**
- `source`: `PathResolver` — The source to consult first from now on.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.sources.insert`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 5)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state_trajectory_plotter.py:17 (<module>)`
- Test references: `test/cramph_test/test_statechart/test_gantt_plotter_layout.py:12 (<module>)`, `test/giskardpy_test/test_motion_statechart/test_translation_rotation_balance.py:17 (<module>)`, `test/semantic_digital_twin_test/test_adapters/test_dataset_server.py:154 (TestCopiedMeshLoads.test_reading_through_the_server_matches_reading_the_file)`, `test/semantic_digital_twin_test/test_adapters/test_dataset_server.py:246 (TestMeshReadsThroughRegisteredSources.test_registered_source_answers_the_reference)`, `test/semantic_digital_twin_test/test_plotters/test_world_state_trajectory_plotter.py:13 (<module>)`

#### `MeshFileSources.resolve`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/mesh_file_storage.py:L51-L59`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/mesh_file_storage.py#L51-L59) (9 LOC)

```python
def resolve(self, uri: str) -> Path
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `uri`: `str` — The reference a mesh records.

**Returns:** `Path` — The readable local path of the file it names.

**Implementation Details:**
- Key calls: `Path`, `source.supports`, `source.resolve`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:924 (Mesh.local_file)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_dataset_server.py:243 (TestMeshReadsThroughRegisteredSources.test_reference_is_answered_with_itself_when_nothing_claims_it)`

### Class `ProcessLiveness`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/mesh_file_storage.py:L65-L75`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/mesh_file_storage.py#L65-L75) | **Bases:** `ABC` | **Class references:** 2 prod, 2 test

Answers whether a process is still running.

#### `ProcessLiveness.is_alive`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/mesh_file_storage.py:L71-L75`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/mesh_file_storage.py#L71-L75) (5 LOC)

```python
@abstractmethod
def is_alive(self, process_id: int) -> bool
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `process_id`: `int` — The process to ask about.

**Returns:** `bool` — Whether a process with that id is running.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 25)
- Overridden by: `semantic_digital_twin.world_description.mesh_file_storage.RunningProcessLiveness.is_alive`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/mesh_file_storage.py:189 (MeshFileStorage.remove_abandoned_roots)`
- Test references: `test/cramph_test/test_statechart/test_statechart.py:691 (test_thread_payload_monitor_cleanup_stops_worker)`, `test/cramph_test/test_statechart/test_statechart.py:696 (test_thread_payload_monitor_cleanup_stops_worker)`, `test/giskardpy_test/test_ros2_stuff/test_client_presence.py:483 (TestHeartbeatWithoutItsNodeBeingSpun.test_a_stopped_presence_check_leaves_no_thread_behind)`, `test/giskardpy_test/test_ros2_stuff/test_client_presence.py:494 (TestHeartbeatWithoutItsNodeBeingSpun.test_a_stopped_client_leaves_no_thread_behind)`, `test/giskardpy_test/test_ros2_stuff/test_debug_expression_publisher.py:660 (test_waiting_for_publishes_returns_after_publishing_raised_with_a_submission_pending)` (+20 more)

### Class `RunningProcessLiveness`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/mesh_file_storage.py:L79-L85`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/mesh_file_storage.py#L79-L85) | **Bases:** `ProcessLiveness` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

Answers from the process table of the machine this runs on.

#### `RunningProcessLiveness.is_alive`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/mesh_file_storage.py:L84-L85`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/mesh_file_storage.py#L84-L85) (2 LOC)

```python
def is_alive(self, process_id: int) -> bool
```

**Explanation:** Checks whether the OS process identified by `process_id` is still running via `psutil.pid_exists(process_id)`. Used by `MeshFileStorage` to detect and clean up temporary mesh directories left behind by crashed processes.

**Parameters:**
- `process_id`: `int` — The process to ask about.

**Returns:** `bool` — Whether a process with that id is running.

**Implementation Details:**
- Key calls: `psutil.pid_exists`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 25)
- Overrides: `semantic_digital_twin.world_description.mesh_file_storage.ProcessLiveness.is_alive`
- Polymorphic/dynamic production references: `giskardpy/src/giskardpy/middleware/ros2/motion_server.py:213 (MotionServer.stop)`, `segmind/src/segmind/event_segmentation.py:209 (Segmind.is_watching)`
- Test references: `test/cramph_test/test_statechart/test_statechart.py:691 (test_thread_payload_monitor_cleanup_stops_worker)`, `test/cramph_test/test_statechart/test_statechart.py:696 (test_thread_payload_monitor_cleanup_stops_worker)`, `test/giskardpy_test/test_ros2_stuff/test_client_presence.py:483 (TestHeartbeatWithoutItsNodeBeingSpun.test_a_stopped_presence_check_leaves_no_thread_behind)`, `test/giskardpy_test/test_ros2_stuff/test_client_presence.py:494 (TestHeartbeatWithoutItsNodeBeingSpun.test_a_stopped_client_leaves_no_thread_behind)`, `test/giskardpy_test/test_ros2_stuff/test_debug_expression_publisher.py:660 (test_waiting_for_publishes_returns_after_publishing_raised_with_a_submission_pending)` (+20 more)

### Class `MeshFileStorage`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/mesh_file_storage.py:L89-L191`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/mesh_file_storage.py#L89-L191) | **Decorators:** `@dataclass` | **Class references:** 5 prod, 19 test

The place this process writes exported mesh files to.

Each export gets a directory of its own beneath a single root, so a material or
texture written beside a mesh belongs to that mesh alone. The root is removed when the
process exits, which makes an exported path valid for exactly as long as the process
that wrote it.

> **Note:** The root is created when this class is first instantiated, not on import, so
    a process that exports no mesh writes nothing.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `root_prefix` | `ClassVar[str]` | `'semantic_digital_twin_meshes_'` | Marks a temporary directory as a mesh session root of this package. |
| `temporary_directory` | `Path` | `field(default_factory=lambda: Path(tempfile.gettempdir()))` | The directory the root is created in, and the one searched for abandoned roots. |
| `process_liveness` | `ProcessLiveness` | `field(default_factory=RunningProcessLiveness)` | Decides whether the process a root is named after is still running. |
| `owner_process_id` | `int` | `field(init=False, default_factory=os.getpid)` | The process that created the root, and the only one permitted to remove it. |
| `root` | `Path` | `field(init=False)` | The directory every mesh this process exports lives beneath. |

#### `MeshFileStorage.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/mesh_file_storage.py:L129-L137`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/mesh_file_storage.py#L129-L137) (9 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Creates a process-scoped temporary root directory under `self.temporary_directory` prefixed with `self.root_prefix` and `self.owner_process_id`, registers `self.remove` with `atexit`, and immediately purges orphaned directories from dead processes via `self.remove_abandoned_roots()`.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.root`
- Key calls: `self.remove_abandoned_roots`, `atexit.register`, `Path`, `tempfile.mkdtemp`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `MeshFileStorage.create_mesh_directory`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/mesh_file_storage.py:L140-L150`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/mesh_file_storage.py#L140-L150) (11 LOC)

```python
@staticmethod
def create_mesh_directory(parent: Path) -> Path
```

**Explanation:** Create a directory holding a single mesh export.

The name carries the creating process, so a mesh file named after its directory
stays unique even against exports placed under a different parent.

**Parameters:**
- `parent`: `Path` — The directory to create the mesh's directory in.

**Returns:** `Path` — The path of the created directory.

**Implementation Details:**
- Key calls: `Path`, `tempfile.mkdtemp`, `os.getpid`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1113 (Mesh.from_trimesh)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/mesh_file_storage.py:158 (MeshFileStorage.allocate_directory)`

#### `MeshFileStorage.allocate_directory`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/mesh_file_storage.py:L152-L158`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/mesh_file_storage.py#L152-L158) (7 LOC)

```python
def allocate_directory(self) -> Path
```

**Explanation:** Create a directory holding a single mesh export inside this process's root.

**Returns:** `Path` — The path of the created directory.

**Implementation Details:**
- Key calls: `self.create_mesh_directory`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1111 (Mesh.from_trimesh)`

#### `MeshFileStorage.remove`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/mesh_file_storage.py:L160-L170`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/mesh_file_storage.py#L160-L170) (11 LOC)

```python
def remove(self) -> None
```

**Explanation:** Delete the root and every mesh exported into it.

Does nothing in a process that inherited the root by forking, so a child exiting
cannot take the files away from the parent that owns them.

**Returns:** `None`

**Implementation Details:**
- Key calls: `shutil.rmtree`, `atexit.unregister`, `os.getpid`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/mesh_file_storage.py:136 (MeshFileStorage.__post_init__)`
- Test references: `test/semantic_digital_twin_test/test_geometry/conftest.py:16 (mesh_file_storage)`, `test/semantic_digital_twin_test/test_geometry/test_mesh_file_storage.py:91 (test_remove_deletes_the_session_root)`

#### `MeshFileStorage.remove_abandoned_roots`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/mesh_file_storage.py:L172-L191`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/mesh_file_storage.py#L172-L191) (20 LOC)

```python
def remove_abandoned_roots(self) -> None
```

**Explanation:** Delete the roots of processes that are no longer running.

A root outlives its process whenever that process is killed instead of allowed to
exit, because nothing runs at shutdown to clean up after it then.

> **Warning:** A process is recognised by its id, which is unique only within a
    process namespace. Containers sharing a temporary directory see each other's
    ids and would need another way to tell a live root apart.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.temporary_directory.glob`, `candidate.name[len(self.root_prefix):].split`, `len`, `process_id.isdigit`, `self.process_liveness.is_alive`, `int`, `shutil.rmtree`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/mesh_file_storage.py:137 (MeshFileStorage.__post_init__)`
