[Master Index](../../../../README.md) / [Package Guide (`root`)](../../../README.md)

# Module `scripts.cramployer.settings`

- **Source:** [`scripts/cramployer/settings.py`](../../../../../../scripts/cramployer/settings.py) (160 lines)
- **Package / Subpackage:** `root/scripts`
- **Definitions:** 1 classes, 0 top-level functions, 3 total functions/methods (3 active, 0 test-only, 0 unreferenced)

## Overview

Host deployment configuration dataclass (`DeploymentSettings`) parsed from the shell environment exported by `./cramployer` via `DeploymentSettings.from_json`. Stores editable checkout paths (`source_checkout`, `robot_workspace_sources`), git clone coordinates, host UID/GID ownership, dependency/extra selections, Compose project name, ordered `compose_files`, and a snapshot of `process_environment`, and provides `build_compose_command` and `run` as the shared subprocess execution gateway for all Cramployer commands and features.

> **Module docstring:** Host deployment settings parsed from the shell configuration environment.

## Contents

- **Classes:** [`DeploymentSettings`](#class-deploymentsettings) (3 methods)

## Classes

### Class `DeploymentSettings`

**Source:** [`scripts/cramployer/settings.py:L23-L160`](../../../../../../scripts/cramployer/settings.py#L23-L160) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 13 prod, 25 test

Source locations and image settings for a development environment.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `deployment_directory` | `Path` | *(required)* | Directory containing deployment configuration and scripts. |
| `source_checkout` | `Path` | *(required)* | Editable CRAM checkout mounted in development containers. |
| `robot_workspace_sources` | `Path` | *(required)* | Editable ROS package sources. |
| `repository_address` | `str` | `'https://github.com/cram2/cognitive_robot_abstract_machine.git'` | Repository cloned when the editable checkout does not exist. |
| `repository_branch` | `str` | `'main'` | Branch cloned for a new checkout. |
| `user_identifier` | `int` | `field(default_factory=os.getuid)` | Host user identifier for generated file ownership. |
| `group_identifier` | `int` | `field(default_factory=os.getgid)` | Host group identifier for generated file ownership. |
| `dependency_source` | `str` | `DependencySource.DEFAULT` | PyTorch dependency index selection. |
| `additional_packages` | `str` | `OptionalPackage.ROBOKUDO` | Comma-separated packages whose optional dependencies are installed. |
| `workspace_extras` | `str` | `''` | Comma-separated optional workspace features. |
| `project_name` | `str` | `'cramployer'` | Compose project identifying development containers. |
| `compose_files` | `list[Path]` | `field(default_factory=lambda: [Path('compose.yaml')])` | Compose files applied in order. |
| `process_environment` | `dict[str, str]` | `field(default_factory=lambda: os.environ.copy())` | Environment passed to deployment processes. |

#### `DeploymentSettings.from_json`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`scripts/cramployer/settings.py:L98-L125`](../../../../../../scripts/cramployer/settings.py#L98-L125) (28 LOC)

```python
@classmethod
def from_json(class_type, *, payload: dict[str, str], deployment_directory: Path) -> DeploymentSettings
```

**Explanation:** Factory classmethod that constructs `DeploymentSettings` from the flat `dict[str, str]` environment payload exported by `./scripts/cramployer/cramployer` (after sourcing `.env` and exporting `HOST_UID`/`HOST_GID`). Extracts required keys (`CRAM_SOURCE`, `ROS_SOURCE`, `REPOSITORY_URL`, `REPOSITORY_BRANCH`, integer `HOST_UID`/`HOST_GID`, `TORCH_MODE`), applies dataclass defaults for optional keys (`CI_PACKAGES`, `WORKSPACE_EXTRAS`, `COMPOSE_PROJECT_NAME`), and stores a defensive `payload.copy()` as `process_environment`.

**Contract (Docstring):** Parse exported launcher settings from an environment mapping.

**Parameters:**
- `class_type`
- `payload`: `dict[str, str]`
- `deployment_directory`: `Path`

**Returns:** `DeploymentSettings`

**Implementation Details:**
- Key calls: `class_type`, `Path`, `int`, `payload.get`, `payload.copy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within root (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `scripts/cramployer/launch.py:102 (<module>)`

#### `DeploymentSettings.build_compose_command`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`scripts/cramployer/settings.py:L127-L139`](../../../../../../scripts/cramployer/settings.py#L127-L139) (13 LOC)

```python
def build_compose_command(self) -> list[str]
```

**Explanation:** Build the Compose invocation for the selected configuration files.

**Returns:** `list[str]` — Returns `arguments`.

**Implementation Details:**
- Key calls: `arguments.extend`, `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within root (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `scripts/cramployer/commands.py:73 (ContainerCommand.execute)`, `scripts/cramployer/commands.py:242 (EnvironmentSetup.check_native_extension)`, `scripts/cramployer/commands.py:343 (ConfigurationDisplay.execute)`

#### `DeploymentSettings.run`

- **Kind:** `method` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`scripts/cramployer/settings.py:L141-L160`](../../../../../../scripts/cramployer/settings.py#L141-L160) (20 LOC)

```python
def run(self, *, arguments: list[str], capture_output: bool=False, input_text: str | None=None, check: bool=True) -> subprocess.CompletedProcess[str]
```

**Explanation:** Unified subprocess runner used across every Cramployer command, feature, and source container (12 intra-package call sites). Executes `arguments` via `subprocess.run` with `cwd=self.deployment_directory`, `env=self.process_environment`, `text=True`, optional `capture_output` and `input_text`, and `check=True` by default, returning the `CompletedProcess[str]` so all Docker, Git, and `xauth` invocations share consistent working directory and environment handling.

**Contract (Docstring):** Run a deployment process, raising on failure unless checking is disabled.

**Parameters:**
- `arguments`: `list[str]`
- `capture_output`: `bool` = `False`
- `input_text`: `str | None` = `None`
- `check`: `bool` = `True`

**Returns:** `subprocess.CompletedProcess[str]`

**Implementation Details:**
- Key calls: `subprocess.run`

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Repository utility script entry point (cross-pkg: 0, intra-pkg: 12, dynamic: 0, tests: 0)
- Intra-package callers: `scripts/cramployer/commands.py:83 (ContainerCommand.execute)`, `scripts/cramployer/commands.py:158 (EnvironmentSetup.prepare_checkout)`, `scripts/cramployer/commands.py:182 (EnvironmentSetup.build_base_image)`, `scripts/cramployer/commands.py:236 (EnvironmentSetup.build_development_image)`, `scripts/cramployer/commands.py:261 (EnvironmentSetup.check_native_extension)`, `scripts/cramployer/commands.py:276 (RootShell.execute)` (+6 more)
