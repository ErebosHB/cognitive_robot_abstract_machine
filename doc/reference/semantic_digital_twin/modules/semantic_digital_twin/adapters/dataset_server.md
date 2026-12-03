[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.adapters.dataset_server`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/dataset_server.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/dataset_server.py) (204 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 4 classes, 0 top-level functions, 9 total functions/methods (8 active, 1 test-only, 0 unreferenced)

## Overview

Provides `DatasetServer`, `ListedItem`, `ListedItemKind`, and `DatasetServerVariable` for listing and downloading dataset files from an HTTP/WebDAV dataset server configured via environment variables.

## Contents

- **Classes:** [`ListedItemKind`](#class-listeditemkind) (0 methods), [`ListedItem`](#class-listeditem) (1 methods), [`DatasetServerVariable`](#class-datasetservervariable) (0 methods), [`DatasetServer`](#class-datasetserver) (8 methods)

## Classes

### Class `ListedItemKind`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/dataset_server.py:L21-L27`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/dataset_server.py#L21-L27) | **Bases:** `StrEnum` | **Class references:** 3 prod, 2 test

The kinds of item a directory listing distinguishes.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ListedItem`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/dataset_server.py:L31-L55`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/dataset_server.py#L31-L55) | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

One item of a directory listing.

The listing is the server's, so its field names and the path into it are written
here once rather than at every use.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `str` | *(required)* | The item's name within the directory that was listed. |
| `kind` | `ListedItemKind` | *(required)* | Whether the item is a file or a directory. |

#### `ListedItem.from_json`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/dataset_server.py:L50-L55`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/dataset_server.py#L50-L55) (6 LOC)

```python
@classmethod
def from_json(cls, data: dict[str, Any]) -> Self
```

**Explanation:** Deserializes and reconstructs an instance from a JSON dictionary payload.

**Parameters:**
- `data`: `dict[str, Any]` — One element of a listing.

**Returns:** `Self` — The item it describes.

**Implementation Details:**
- Key calls: `cls`, `ListedItemKind`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/dataset_server.py:157 (DatasetServer.list_directory)`

### Class `DatasetServerVariable`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/dataset_server.py:L61-L68`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/dataset_server.py#L61-L68) | **Bases:** `StrEnum` | **Class references:** 3 prod, 7 test

Environment variables describing the dataset server to read from.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `DatasetServer`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/dataset_server.py:L72-L204`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/dataset_server.py#L72-L204) | **Bases:** `PathResolver` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 5 test

A dataset that lives on another machine and is read over http.

A mesh is a directory rather than a file -- the material and texture files beside it
are found by name relative to it -- so a reference is answered by copying the whole
directory containing it into `cache` and answering with the copy. Every
consumer that expects a readable path therefore gets one, and the names inside the
directory are the ones the mesh refers to.

> **Note:** A cached directory is never checked against the server again, which holds
    because a dataset addressed by the content hash of its entries never changes one.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `base_url` | `str` | *(required)* | The address serving `dataset_root`. |
| `dataset_root` | `PurePosixPath` | *(required)* | The dataset's location on the machine holding it, which is what the references recorded against it are written relative to. |
| `cache` | `Path` | `field(default_factory=lambda: create_cache_dir('dataset_server'))` | The directory the dataset's files are copied into on this machine, defaulting to the one this package keeps everything else it downloads in. |
| `session` | `requests.Session` | `field(default_factory=requests.Session)` | The connection the requests are made on, reused so a directory and its files cost one handshake between them rather than one each. |
| `timeout` | `timedelta` | `timedelta(seconds=30)` | How long to wait for a single request. |
| `completion_marker` | `str` | `'.entry-complete'` | Written into a cached directory once every file in it has arrived, so a directory left behind by an interrupted copy is fetched again rather than read short. |

#### `DatasetServer.from_environment`

- **Kind:** `classmethod` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/dataset_server.py:L121-L137`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/dataset_server.py#L121-L137) (17 LOC)

```python
@classmethod
def from_environment(cls) -> Self | None
```

**Explanation:** Build the server the environment describes.

**Returns:** `Self | None` — The server, or `None` where no address is set.

**Implementation Details:**
- Key calls: `Path`, `os.environ.get`, `cls`, `PurePosixPath`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (3 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Test references: `test/semantic_digital_twin_test/test_adapters/test_dataset_server.py:265 (TestServerIsDescribedByTheEnvironment.test_no_server_without_an_address)`, `test/semantic_digital_twin_test/test_adapters/test_dataset_server.py:274 (TestServerIsDescribedByTheEnvironment.test_address_and_cache_are_read_from_the_environment)`, `test/semantic_digital_twin_test/test_adapters/test_dataset_server.py:286 (TestServerIsDescribedByTheEnvironment.test_cache_defaults_to_the_directory_the_package_downloads_into)`

#### `DatasetServer.supports`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/dataset_server.py:L139-L140`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/dataset_server.py#L139-L140) (2 LOC)

```python
def supports(self, uri: str) -> bool
```

**Explanation (Inherited from `semantic_digital_twin.adapters.package_resolver.PathResolver.supports`):** Checks if the URI is supported by this resolver.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `uri`: `str`

**Returns:** `bool` — Returns `uri.startswith(f'{self.dataset_root}/')`.

**Implementation Details:**
- Key calls: `uri.startswith`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Overrides: `semantic_digital_twin.adapters.package_resolver.PathResolver.supports`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/dataset_server.py:143 (DatasetServer.resolve)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_dataset_server.py:200 (TestOnlyReferencesBelowTheRootAreClaimed.test_path_outside_the_root_is_not_claimed)`

#### `DatasetServer.resolve`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/dataset_server.py:L142-L149`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/dataset_server.py#L142-L149) (8 LOC)

```python
def resolve(self, uri: str) -> str
```

**Explanation (Inherited from `semantic_digital_twin.adapters.package_resolver.PathResolver.resolve`):** Resolves a URI to an absolute local file path.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `uri`: `str`

**Returns:** `str` — Returns `str(cached_directory / relative_file.name)`.

**Implementation Details:**
- Key calls: `str`, `(cached_directory / self.completion_marker).is_file`, `self._copy_directory`, `PurePosixPath(uri).relative_to`, `PurePosixPath`, `self.supports`, `PathResolutionError`
- Raises: `PathResolutionError`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.package_resolver.PathResolver.resolve) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.package_resolver.PathResolver.resolve`

#### `DatasetServer.list_directory`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/dataset_server.py:L151-L157`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/dataset_server.py#L151-L157) (7 LOC)

```python
def list_directory(self, relative_directory: PurePosixPath) -> list[ListedItem]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `relative_directory`: `PurePosixPath` — The directory to list, relative to the dataset root.

**Returns:** `list[ListedItem]` — What the server reports the directory holds.

**Implementation Details:**
- Key calls: `ListedItem.from_json`, `response.json`, `self._get`, `self._url`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/dataset_server.py:173 (DatasetServer._copy_directory)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_dataset_server.py:131 (TestEntryIsCopiedWhole.test_directories_in_a_listing_are_not_copied)`

#### `DatasetServer._copy_directory`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/dataset_server.py:L159-L177`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/dataset_server.py#L159-L177) (19 LOC)

```python
def _copy_directory(self, relative_directory: PurePosixPath, destination: Path) -> None
```

**Explanation:** Copy every file of a directory into the cache.

Each file is written under a temporary name and moved into place, and the marker
is written last, so a copy that is interrupted leaves nothing that reads as
complete.

**Parameters:**
- `relative_directory`: `PurePosixPath` — The directory to copy, relative to the dataset root.
- `destination`: `Path` — The directory to copy it into.

**Returns:** `None`

**Implementation Details:**
- Key calls: `(destination / self.completion_marker).write_bytes`, `self.list_directory`, `self._copy_file`, `destination.mkdir`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/dataset_server.py:148 (DatasetServer.resolve)`

#### `DatasetServer._copy_file`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/dataset_server.py:L179-L187`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/dataset_server.py#L179-L187) (9 LOC)

```python
def _copy_file(self, relative_file: PurePosixPath, destination: Path) -> None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `relative_file`: `PurePosixPath` — The file to copy, relative to the dataset root.
- `destination`: `Path` — The path to write it to.

**Returns:** `None`

**Implementation Details:**
- Key calls: `os.replace`, `partial.write_bytes`, `destination.with_name`, `self._get`, `self._url`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/dataset_server.py:176 (DatasetServer._copy_directory)`

#### `DatasetServer._url`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/dataset_server.py:L189-L194`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/dataset_server.py#L189-L194) (6 LOC)

```python
def _url(self, relative_path: PurePosixPath) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `relative_path`: `PurePosixPath` — A path relative to the dataset root.

**Returns:** `str` — The address serving it.

**Implementation Details:**
- Key calls: `self.base_url.rstrip`, `quote`, `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/dataset_server.py:156 (DatasetServer.list_directory)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/dataset_server.py:184 (DatasetServer._copy_file)`

#### `DatasetServer._get`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/dataset_server.py:L196-L204`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/dataset_server.py#L196-L204) (9 LOC)

```python
def _get(self, url: str) -> requests.Response
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `url`: `str` — The address to request.

**Returns:** `requests.Response` — The answer, which is an answer of success.

**Implementation Details:**
- Key calls: `DatasetServerError`, `self.session.get`, `self.timeout.total_seconds`
- Raises: `DatasetServerError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/dataset_server.py:156 (DatasetServer.list_directory)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/dataset_server.py:184 (DatasetServer._copy_file)`
