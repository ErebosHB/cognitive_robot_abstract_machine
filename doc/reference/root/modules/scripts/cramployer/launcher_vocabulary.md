[Master Index](../../../../README.md) / [Package Guide (`root`)](../../../README.md)

# Module `scripts.cramployer.launcher_vocabulary`

- **Source:** [`scripts/cramployer/launcher_vocabulary.py`](../../../../../../scripts/cramployer/launcher_vocabulary.py) (267 lines)
- **Package / Subpackage:** `root/scripts`
- **Definitions:** 12 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Zero-dependency `StrEnum` and `IntEnum` vocabulary centralizing every external environment variable (`EnvironmentVariable`), feature toggle (`FeatureSetting`), exit code (`ExitStatus`), public subcommand (`CommandName`), executable name (`Executable`), Docker/Compose flag (`DockerArgument`), image/container/path constant (`DeploymentName`), build arg (`BuildArgument`), and subprocess flag (`GitArgument`, `ArchiveArgument`, `AuthorizationArgument`, `ContainerArgument`) used by the host-side Cramployer launcher.

> **Module docstring:** External command and configuration names understood by the host launcher.

## Contents

- **Classes:** [`EnvironmentVariable`](#class-environmentvariable) (0 methods), [`FeatureSetting`](#class-featuresetting) (0 methods), [`ExitStatus`](#class-exitstatus) (0 methods), [`CommandName`](#class-commandname) (0 methods), [`Executable`](#class-executable) (0 methods), [`DockerArgument`](#class-dockerargument) (0 methods), [`DeploymentName`](#class-deploymentname) (0 methods), [`BuildArgument`](#class-buildargument) (0 methods), [`GitArgument`](#class-gitargument) (0 methods), [`ArchiveArgument`](#class-archiveargument) (0 methods), [`AuthorizationArgument`](#class-authorizationargument) (0 methods), [`ContainerArgument`](#class-containerargument) (0 methods)

## Classes

### Class `EnvironmentVariable`

**Source:** [`scripts/cramployer/launcher_vocabulary.py:L10-L40`](../../../../../../scripts/cramployer/launcher_vocabulary.py#L10-L40) | **Bases:** `StrEnum` | **Class references:** 19 prod, 31 test

Environment supplied by the launcher's shell configuration.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `FeatureSetting`

**Source:** [`scripts/cramployer/launcher_vocabulary.py:L43-L49`](../../../../../../scripts/cramployer/launcher_vocabulary.py#L43-L49) | **Bases:** `StrEnum` | **Class references:** 2 prod, 2 test

Feature enablement values accepted by the launcher.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ExitStatus`

**Source:** [`scripts/cramployer/launcher_vocabulary.py:L52-L60`](../../../../../../scripts/cramployer/launcher_vocabulary.py#L52-L60) | **Bases:** `IntEnum` | **Class references:** 9 prod, 20 test

Outcomes of launcher command selection and resource checks.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `CommandName`

**Source:** [`scripts/cramployer/launcher_vocabulary.py:L64-L84`](../../../../../../scripts/cramployer/launcher_vocabulary.py#L64-L84) | **Bases:** `StrEnum` | **Class references:** 11 prod, 31 test

Public commands and aliases exposed by the launcher.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Executable`

**Source:** [`scripts/cramployer/launcher_vocabulary.py:L87-L101`](../../../../../../scripts/cramployer/launcher_vocabulary.py#L87-L101) | **Bases:** `StrEnum` | **Class references:** 23 prod, 10 test

Host and container executables invoked by deployment commands.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `DockerArgument`

**Source:** [`scripts/cramployer/launcher_vocabulary.py:L104-L156`](../../../../../../scripts/cramployer/launcher_vocabulary.py#L104-L156) | **Bases:** `StrEnum` | **Class references:** 32 prod, 28 test

Docker subcommands and options used by deployment operations.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `DeploymentName`

**Source:** [`scripts/cramployer/launcher_vocabulary.py:L159-L187`](../../../../../../scripts/cramployer/launcher_vocabulary.py#L159-L187) | **Bases:** `StrEnum` | **Class references:** 18 prod, 14 test

Docker image references, container settings, and deployment paths.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `BuildArgument`

**Source:** [`scripts/cramployer/launcher_vocabulary.py:L190-L202`](../../../../../../scripts/cramployer/launcher_vocabulary.py#L190-L202) | **Bases:** `StrEnum` | **Class references:** 6 prod, 0 test

Image configuration arguments supplied by setup.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `GitArgument`

**Source:** [`scripts/cramployer/launcher_vocabulary.py:L206-L214`](../../../../../../scripts/cramployer/launcher_vocabulary.py#L206-L214) | **Bases:** `StrEnum` | **Class references:** 4 prod, 0 test

Git arguments for creating an editable checkout.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ArchiveArgument`

**Source:** [`scripts/cramployer/launcher_vocabulary.py:L217-L229`](../../../../../../scripts/cramployer/launcher_vocabulary.py#L217-L229) | **Bases:** `StrEnum` | **Class references:** 7 prod, 0 test

Archive extraction arguments for host source initialization.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `AuthorizationArgument`

**Source:** [`scripts/cramployer/launcher_vocabulary.py:L232-L242`](../../../../../../scripts/cramployer/launcher_vocabulary.py#L232-L242) | **Bases:** `StrEnum` | **Class references:** 5 prod, 0 test

Arguments accepted by the desktop authorization executable.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ContainerArgument`

**Source:** [`scripts/cramployer/launcher_vocabulary.py:L245-L267`](../../../../../../scripts/cramployer/launcher_vocabulary.py#L245-L267) | **Bases:** `StrEnum` | **Class references:** 11 prod, 5 test

Shell and smoke-test arguments executed inside development containers.

*No methods defined directly on this class (pure data/enum/marker class).*
