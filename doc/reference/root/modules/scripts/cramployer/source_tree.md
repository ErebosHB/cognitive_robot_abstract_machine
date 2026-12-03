[Master Index](../../../../README.md) / [Package Guide (`root`)](../../../README.md)

# Module `scripts.cramployer.source_tree`

- **Source:** [`scripts/cramployer/source_tree.py`](../../../../../../scripts/cramployer/source_tree.py) (58 lines)
- **Package / Subpackage:** `root/scripts`
- **Definitions:** 3 classes, 0 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Metadata-independent directory content comparator used by `SourceContainer.matches_sources` to detect drift between editable host ROS sources and the base Docker image's ROS source archive. `SourceTree.read_files` walks a root directory while skipping `.git` and `__pycache__` (`IgnoredDirectory`), representing each symlink by its raw `readlink()` target and each regular file by its streaming SHA-256 `hashlib.file_digest` inside a `SourceFile` dataclass map.

> **Module docstring:** Content comparison of editable ROS sources and image sources.

## Contents

- **Classes:** [`IgnoredDirectory`](#class-ignoreddirectory) (0 methods), [`SourceFile`](#class-sourcefile) (0 methods), [`SourceTree`](#class-sourcetree) (1 methods)

## Classes

### Class `IgnoredDirectory`

**Source:** [`scripts/cramployer/source_tree.py:L16-L22`](../../../../../../scripts/cramployer/source_tree.py#L16-L22) | **Bases:** `StrEnum` | **Class references:** 1 prod, 3 test

Metadata excluded from ROS source comparisons.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SourceFile`

**Source:** [`scripts/cramployer/source_tree.py:L26-L32`](../../../../../../scripts/cramployer/source_tree.py#L26-L32) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 2 test

Content or symbolic link target of a source file.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `content_digest` | `str \| None` | `None` | SHA-256 digest of a regular file's contents. |
| `link_target` | `Path \| None` | `None` | Target of a symbolic link without following it. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SourceTree`

**Source:** [`scripts/cramployer/source_tree.py:L36-L58`](../../../../../../scripts/cramployer/source_tree.py#L36-L58) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 5 test

A ROS source directory whose content can be compared independently of metadata.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `directory` | `Path` | *(required)* | Root of the source files to inspect. |

#### `SourceTree.read_files`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`scripts/cramployer/source_tree.py:L42-L58`](../../../../../../scripts/cramployer/source_tree.py#L42-L58) (17 LOC)

```python
def read_files(self) -> dict[Path, SourceFile]
```

**Explanation:** Recursively scans `self.directory` via `rglob("*")` to construct a metadata-independent `dict[Path, SourceFile]` manifest keyed by relative path. Skips any path containing `.git` or `__pycache__` (`IgnoredDirectory`), records symbolic links via their literal `readlink()` target without dereferencing, and hashes regular files using streaming SHA-256 (`hashlib.file_digest`), enabling deterministic content equality checks in `SourceContainer.matches_sources`.

**Contract (Docstring):** Describe regular files and symbolic links, excluding repository metadata.

**Returns:** `dict[Path, SourceFile]`

**Implementation Details:**
- Key calls: `self.directory.rglob`, `path.relative_to`, `any`, `path.is_symlink`, `SourceFile`, `path.readlink`, `path.is_file`, `path.open`, `hashlib.file_digest(stream, hashlib.sha256).hexdigest`, `hashlib.file_digest`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within root (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 4)
- Intra-package callers: `scripts/cramployer/source_container.py:130 (SourceContainer.matches_sources)`, `scripts/cramployer/source_container.py:129 (SourceContainer.matches_sources)`
- Test references: `test/cramployer_test/test_source_tree.py:38 (test_source_tree_ignores_metadata)`, `test/cramployer_test/test_source_tree.py:47 (test_source_tree_records_symlink_target_without_following_it)`, `test/cramployer_test/test_source_tree.py:56 (test_source_tree_detects_equal_size_content_edits)`, `test/cramployer_test/test_source_tree.py:58 (test_source_tree_detects_equal_size_content_edits)`
