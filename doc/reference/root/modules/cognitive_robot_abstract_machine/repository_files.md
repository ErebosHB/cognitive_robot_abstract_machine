[Master Index](../../../README.md) / [Package Guide (`root`)](../../README.md)

# Module `cognitive_robot_abstract_machine.repository_files`

- **Source:** [`cognitive_robot_abstract_machine/repository_files.py`](../../../../../cognitive_robot_abstract_machine/repository_files.py) (57 lines)
- **Package / Subpackage:** `root/cognitive_robot_abstract_machine`
- **Definitions:** 2 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

`PathEnumeration` definitions (`RepositoryFile` and `RepositoryDirectory`) providing single-source-of-truth repository-relative `Path` constants for key configuration files (`.github/CODEOWNERS`, `.github/labeler.yml`, `.github/workflows/pr_api_break_check.yml`, `.github/continuous_integration_jobs.toml`, `pyproject.toml`) and directories (`test`). Shared across `agent_rules.py`, `scripts/select_continuous_integration_jobs.py`, `scripts/run_library_tests.py`, and repository consistency tests.

> **Module docstring:** The files of this repository that code refers to by path.

## Contents

- **Classes:** [`RepositoryFile`](#class-repositoryfile) (0 methods), [`RepositoryDirectory`](#class-repositorydirectory) (0 methods)

## Classes

### Class `RepositoryFile`

**Source:** [`cognitive_robot_abstract_machine/repository_files.py:L14-L43`](../../../../../cognitive_robot_abstract_machine/repository_files.py#L14-L43) | **Bases:** `PathEnumeration` | **Class references:** 8 prod, 4 test

The files of this repository, by their path relative to its root.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `RepositoryDirectory`

**Source:** [`cognitive_robot_abstract_machine/repository_files.py:L49-L57`](../../../../../cognitive_robot_abstract_machine/repository_files.py#L49-L57) | **Bases:** `PathEnumeration` | **Class references:** 0 prod, 2 test

The directories of this repository, by their path relative to its root.

*No methods defined directly on this class (pure data/enum/marker class).*
