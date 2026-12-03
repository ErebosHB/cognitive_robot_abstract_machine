[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-development-tools`)](../../../README.md)

# Module `krrood.development_tools.generated_file`

- **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/generated_file.py`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/generated_file.py) (50 lines)
- **Package / Subpackage:** `krrood/krrood-development-tools`
- **Definitions:** 1 classes, 0 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Defines the abstract `GeneratedFile` base class (requiring `path` and `text` properties) with `is_current()` verification and idempotent `write()` creating parent directories and returning whether content changed. Shared by `AgentsInstructions`, `SkillInstructions`, and `IssueFormFile`.

> **Module docstring:** Files whose content a `krrood` subcommand generates.

## Contents

- **Classes:** [`GeneratedFile`](#class-generatedfile) (4 methods)

## Classes

### Class `GeneratedFile`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/generated_file.py:L13-L50`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/generated_file.py#L13-L50) | **Bases:** `ABC` | **Class references:** 7 prod, 0 test

A file whose whole content is generated, which only its generator writes.

#### `GeneratedFile.path`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/generated_file.py:L20-L23`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/generated_file.py#L20-L23) (4 LOC)

```python
@property
@abstractmethod
def path(self) -> Path
```

**Explanation:** Where the file lies.

**Returns:** `Path`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 4, tests: 0)
- Overridden by: `krrood.development_tools.agents.instructions.AgentsInstructions.path`, `krrood.development_tools.agents.instructions.SkillInstructions.path`, `krrood.development_tools.issue_forms.issue_form_files.IssueFormFile.path`
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/generated_file.py:36 (GeneratedFile.is_current)`, `krrood/krrood-development-tools/src/krrood/development_tools/generated_file.py:38 (GeneratedFile.is_current)`, `krrood/krrood-development-tools/src/krrood/development_tools/generated_file.py:48 (GeneratedFile.write)`, `krrood/krrood-development-tools/src/krrood/development_tools/generated_file.py:49 (GeneratedFile.write)`

#### `GeneratedFile.text`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/generated_file.py:L27-L30`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/generated_file.py#L27-L30) (4 LOC)

```python
@property
@abstractmethod
def text(self) -> str
```

**Explanation:** The content the file must have.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overridden by: `krrood.development_tools.agents.instructions.AgentsInstructions.text`, `krrood.development_tools.agents.instructions.SkillInstructions.text`, `krrood.development_tools.issue_forms.issue_form_files.IssueFormFile.text`
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/generated_file.py:38 (GeneratedFile.is_current)`, `krrood/krrood-development-tools/src/krrood/development_tools/generated_file.py:49 (GeneratedFile.write)`

#### `GeneratedFile.is_current`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/generated_file.py:L32-L38`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/generated_file.py#L32-L38) (7 LOC)

```python
def is_current(self) -> bool
```

**Explanation:** Implementation defined in source.

**Returns:** `bool` — Whether the file exists and equals `text`.

**Implementation Details:**
- Key calls: `self.path.read_text`, `self.path.is_file`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/generated_file.py:46 (GeneratedFile.write)`

#### `GeneratedFile.write`

- **Kind:** `method` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/generated_file.py:L40-L50`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/generated_file.py#L40-L50) (11 LOC)

```python
def write(self) -> bool
```

**Explanation:** Write the file, and the directories it lies in, replacing whatever it held.

**Returns:** `bool` — Whether the file changed.

**Implementation Details:**
- Key calls: `self.path.write_text`, `self.path.parent.mkdir`, `self.is_current`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Framework lifecycle / serialization / visitor / exception hook on active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
