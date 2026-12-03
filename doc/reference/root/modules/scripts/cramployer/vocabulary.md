[Master Index](../../../../README.md) / [Package Guide (`root`)](../../../README.md)

# Module `scripts.cramployer.vocabulary`

- **Source:** [`scripts/cramployer/vocabulary.py`](../../../../../../scripts/cramployer/vocabulary.py) (102 lines)
- **Package / Subpackage:** `root/scripts`
- **Definitions:** 6 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Shared zero-dependency `StrEnum` constants imported by both the container-build installer (`installation.py`, `workspace.py`) and the host launcher (`settings.py`, `commands.py`). Defines TOML/Compose metadata keys (`PayloadKey`), supported optional package bundles (`OptionalPackage`), PyTorch index modes (`DependencySource`), canonical filenames (`FileName`), installer executables (`Program`), and `uv`/`bash`/`python` CLI flags (`CommandArgument`).

> **Module docstring:** Names shared by dependency installation and deployment configuration.

## Contents

- **Classes:** [`PayloadKey`](#class-payloadkey) (0 methods), [`OptionalPackage`](#class-optionalpackage) (0 methods), [`DependencySource`](#class-dependencysource) (0 methods), [`FileName`](#class-filename) (0 methods), [`Program`](#class-program) (0 methods), [`CommandArgument`](#class-commandargument) (0 methods)

## Classes

### Class `PayloadKey`

**Source:** [`scripts/cramployer/vocabulary.py:L10-L30`](../../../../../../scripts/cramployer/vocabulary.py#L10-L30) | **Bases:** `StrEnum` | **Class references:** 4 prod, 2 test

Keys in Compose and project metadata.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `OptionalPackage`

**Source:** [`scripts/cramployer/vocabulary.py:L33-L39`](../../../../../../scripts/cramployer/vocabulary.py#L33-L39) | **Bases:** `StrEnum` | **Class references:** 6 prod, 15 test

Packages with optional dependency installation.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `DependencySource`

**Source:** [`scripts/cramployer/vocabulary.py:L42-L48`](../../../../../../scripts/cramployer/vocabulary.py#L42-L48) | **Bases:** `StrEnum` | **Class references:** 5 prod, 33 test

Sources from which PyTorch dependencies are resolved.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `FileName`

**Source:** [`scripts/cramployer/vocabulary.py:L52-L64`](../../../../../../scripts/cramployer/vocabulary.py#L52-L64) | **Bases:** `StrEnum` | **Class references:** 11 prod, 12 test

Files and directories shared with installation commands.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Program`

**Source:** [`scripts/cramployer/vocabulary.py:L67-L73`](../../../../../../scripts/cramployer/vocabulary.py#L67-L73) | **Bases:** `StrEnum` | **Class references:** 5 prod, 12 test

Executables invoked by the installer.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `CommandArgument`

**Source:** [`scripts/cramployer/vocabulary.py:L76-L102`](../../../../../../scripts/cramployer/vocabulary.py#L76-L102) | **Bases:** `StrEnum` | **Class references:** 11 prod, 17 test

Arguments used to install workspace features and execute shell commands.

*No methods defined directly on this class (pure data/enum/marker class).*
