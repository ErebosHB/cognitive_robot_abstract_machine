[Master Index](../../../../README.md) / [Package Guide (`root`)](../../../README.md)

# Module `scripts.cramployer.launch`

- **Source:** [`scripts/cramployer/launch.py`](../../../../../../scripts/cramployer/launch.py) (106 lines)
- **Package / Subpackage:** `root/scripts`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 1 classes, 0 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Host-side entry point (`python3 -m scripts.cramployer.launch <deployment_dir> [command ...]`) invoked by the `./scripts/cramployer/cramployer` shell wrapper after sourcing `.env`. `DeploymentLauncher` maps public command names (`setup`, `shell`, `root-shell`, `ros-build`, `orm-build`, `config`, `help`/`-h`/`--help`) to `DeploymentCommand` subclasses, activates enabled `ContainerFeature` implementations (`NvidiaAccess`, `GraphicalAccess`) via `ENABLE_NVIDIA` and `ENABLE_GUI`, configures Compose overrides and desktop authorization, and dispatches execution while propagating the command's exit status.

> **Module docstring:** Select deployment command and container feature implementations.

## Contents

- **Classes:** [`DeploymentLauncher`](#class-deploymentlauncher) (1 methods)

## Classes

### Class `DeploymentLauncher`

**Source:** [`scripts/cramployer/launch.py:L35-L95`](../../../../../../scripts/cramployer/launch.py#L35-L95) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 9 test

Compose selected container features and execute a registered deployment command.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `configuration` | `DeploymentSettings` | *(required)* | Host source locations and container settings. |
| `command_types` | `dict[str, type[DeploymentCommand]]` | `field(default_factory=lambda: {CommandName.SETUP: EnvironmentSetup, CommandName.SHELL: DevelopmentShell, CommandName.ROOT_SHELL: RootShell, CommandName.BUILD_ROBOT_WORKSPACE: RobotWorkspaceBuild, CommandName.GENERATE_INTERFACES: InterfaceGeneration, CommandName.CONFIGURATION: ConfigurationDisplay, CommandName.HELP: UsageDisplay, CommandName.SHORT_HELP: UsageDisplay, CommandName.LONG_HELP: UsageDisplay})` | Command implementations selected by public command names. |
| `feature_types` | `dict[str, type[ContainerFeature]]` | `field(default_factory=lambda: {EnvironmentVariable.NVIDIA_ACCESS: NvidiaAccess, EnvironmentVariable.GRAPHICAL_ACCESS: GraphicalAccess})` | Feature implementations selected by configuration environment variables. |

#### `DeploymentLauncher.run`

- **Kind:** `method` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`scripts/cramployer/launch.py:L72-L95`](../../../../../../scripts/cramployer/launch.py#L72-L95) (24 LOC)

```python
def run(self, *, arguments: tuple[str, ...]) -> int
```

**Explanation:** Central host-side dispatch method invoked by `scripts/cramployer/launch.py` after `DeploymentSettings.from_json` parses the exported `.env` environment. Selects the requested subcommand from `arguments[0]` (defaulting to `help`), rejects unknown commands to `stderr` with `ExitStatus.INVALID_SELECTION`, instantiates the registered `DeploymentCommand` subclass, activates every `ContainerFeature` (`NvidiaAccess`, `GraphicalAccess`) whose `EnvironmentVariable` equals `"true"` by calling `feature.configure(..., authorize_desktop=command.authorize_desktop)`, and runs `command.execute(arguments=arguments[1:])`.

**Contract (Docstring):** Execute a selected command after configuring enabled container features.

**Parameters:**
- `arguments`: `tuple[str, ...]`

**Returns:** `int`

**Implementation Details:**
- Key calls: `command.execute`, `feature.configure`, `implementation`, `self.feature_types.items`, `self.configuration.process_environment.get`, `self.command_types[command_name]`, `print`, `next`, `iter`

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block; Repository utility script entry point (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `scripts/cramployer/launch.py:101 (<module>)`
- Test references: `test/cramployer_test/test_deployment_defaults.py:42 (test_shell_offline_is_rejected)`, `test/cramployer_test/test_launcher_features.py:71 (test_hardware_features_compose_independently)`, `test/cramployer_test/test_polymorphic_dispatch.py:39 (test_launcher_executes_an_added_command)`, `test/cramployer_test/test_polymorphic_dispatch.py:61 (test_launcher_composes_an_added_container_feature)`
