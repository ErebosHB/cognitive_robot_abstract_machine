[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-development-tools`)](../../../../README.md)

# Module `krrood.development_tools.agents.repository_files`

- **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/repository_files.py`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/repository_files.py) (32 lines)
- **Package / Subpackage:** `krrood/krrood-development-tools`
- **Definitions:** 1 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Defines the `RepositoryInstructionsFile` `StrEnum` naming the standard repository-root instruction file (`AGENTS.md`) and hook modules (`agent_rules`, `agent_skills`) consumed by `krrood agents-md`, `krrood skills`, and `krrood check`.

> **Module docstring:** The files `krrood agents-md` reads and writes in a repository.

## Contents

- **Classes:** [`RepositoryInstructionsFile`](#class-repositoryinstructionsfile) (0 methods)

## Classes

### Class `RepositoryInstructionsFile`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/repository_files.py:L10-L32`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/repository_files.py#L10-L32) | **Bases:** `StrEnum` | **Class references:** 5 prod, 19 test

The agent instruction files of a repository and the modules they are generated from,
by their paths relative to the repository's root.

*No methods defined directly on this class (pure data/enum/marker class).*
