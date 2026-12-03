[Master Index](../../../../README.md) / [Package Guide (`root`)](../../../README.md)

# Module `scripts.cramployer.commands`

- **Source:** [`scripts/cramployer/commands.py`](../../../../../../scripts/cramployer/commands.py) (366 lines)
- **Package / Subpackage:** `root/scripts`
- **Definitions:** 9 classes, 0 top-level functions, 15 total functions/methods (15 active, 0 test-only, 0 unreferenced)

## Overview

Command-pattern implementations (`DeploymentCommand` hierarchy) executed on the host machine by `DeploymentLauncher` to manage Cramployer Docker development environments without third-party Python dependencies. It provides ephemeral Compose container commands (`ContainerCommand`, `DevelopmentShell`, `RobotWorkspaceBuild`, `InterfaceGeneration`), the full multi-stage `EnvironmentSetup` pipeline (cloning missing checkouts, building `cramployer-base:local`, seeding/diffing ROS sources via `SourceContainer`, building `cramployer:local` via `docker buildx`, running native-extension smoke checks, building ROS, and regenerating ORM interfaces), privileged container attachment (`RootShell`), and inspection utilities (`ConfigurationDisplay`, `UsageDisplay`).

> **Module docstring:** Deployment commands with a shared execution contract.

## Contents

- **Classes:** [`DeploymentCommand`](#class-deploymentcommand) (1 methods), [`ContainerCommand`](#class-containercommand) (2 methods), [`DevelopmentShell`](#class-developmentshell) (1 methods), [`RobotWorkspaceBuild`](#class-robotworkspacebuild) (1 methods), [`InterfaceGeneration`](#class-interfacegeneration) (1 methods), [`EnvironmentSetup`](#class-environmentsetup) (6 methods), [`RootShell`](#class-rootshell) (1 methods), [`ConfigurationDisplay`](#class-configurationdisplay) (1 methods), [`UsageDisplay`](#class-usagedisplay) (1 methods)

## Classes

### Class `DeploymentCommand`

**Source:** [`scripts/cramployer/commands.py:L32-L51`](../../../../../../scripts/cramployer/commands.py#L32-L51) | **Bases:** `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 7 prod, 3 test

Execute one deployment action with the configured host environment.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `configuration` | `DeploymentSettings` | *(required)* | Source paths, process environment, and selected container settings. |
| `authorize_desktop` | `bool` | `field(default=False, init=False)` | Whether this command needs active desktop authorization. |

#### `DeploymentCommand.execute`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`scripts/cramployer/commands.py:L48-L51`](../../../../../../scripts/cramployer/commands.py#L48-L51) (4 LOC)

```python
@abstractmethod
def execute(self, *, arguments: tuple[str, ...]) -> int
```

**Explanation:** Abstract execution contract implemented by every Cramployer host subcommand (`ContainerCommand`, `EnvironmentSetup`, `RootShell`, `ConfigurationDisplay`, `UsageDisplay`). Receives the remaining CLI `arguments` after the subcommand name, performs its host or Docker operation using `self.configuration`, and returns an integer process exit status (`ExitStatus` or the child process's `returncode`) that `DeploymentLauncher.run` propagates as the launcher's exit code.

**Contract (Docstring):** Run the action and return its process exit status.

**Parameters:**
- `arguments`: `tuple[str, ...]`

**Returns:** `int`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overridden by: `scripts.cramployer.commands.ContainerCommand.execute`, `scripts.cramployer.commands.EnvironmentSetup.execute`, `scripts.cramployer.commands.RootShell.execute`, `scripts.cramployer.commands.ConfigurationDisplay.execute`, `scripts.cramployer.commands.UsageDisplay.execute`
- Polymorphic/dynamic production references: `scripts/cramployer/commands.py:140 (EnvironmentSetup.execute)`, `scripts/cramployer/launch.py:95 (DeploymentLauncher.run)`

### Class `ContainerCommand`

**Source:** [`scripts/cramployer/commands.py:L56-L83`](../../../../../../scripts/cramployer/commands.py#L56-L83) | **Bases:** `DeploymentCommand`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

Run a command in an independent development container.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `authorize_desktop` | `bool` | `field(default=True, init=False)` | Authorize desktop forwarding before creating a container. |

#### `ContainerCommand.build_arguments`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`scripts/cramployer/commands.py:L67-L70`](../../../../../../scripts/cramployer/commands.py#L67-L70) (4 LOC)

```python
@abstractmethod
def build_arguments(self, *, arguments: tuple[str, ...]) -> list[str]
```

**Explanation:** Build the command arguments executed inside the container.

**Parameters:**
- `arguments`: `tuple[str, ...]`

**Returns:** `list[str]`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within root (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `scripts.cramployer.commands.DevelopmentShell.build_arguments`, `scripts.cramployer.commands.RobotWorkspaceBuild.build_arguments`, `scripts.cramployer.commands.InterfaceGeneration.build_arguments`
- Intra-package callers: `scripts/cramployer/commands.py:80 (ContainerCommand.execute)`

#### `ContainerCommand.execute`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`scripts/cramployer/commands.py:L72-L83`](../../../../../../scripts/cramployer/commands.py#L72-L83) (12 LOC)

```python
def execute(self, *, arguments: tuple[str, ...]) -> int
```

**Explanation:** Template-method implementation of `DeploymentCommand.execute` shared by ephemeral container commands (`DevelopmentShell`, `RobotWorkspaceBuild`, `InterfaceGeneration`). Builds the base `docker compose --env-file .env -f ...` invocation from `self.configuration.build_compose_command()`, appends `run --rm --no-deps cram` followed by subclass-specific `self.build_arguments(arguments=arguments)`, runs Docker with `check=False`, and returns the container process's exit code.

**Inherited Contract (`scripts.cramployer.commands.DeploymentCommand.execute`):** Run the action and return its process exit status.

**Parameters:**
- `arguments`: `tuple[str, ...]`

**Returns:** `int`

**Implementation Details:**
- Key calls: `self.configuration.run`, `command.extend`, `self.build_arguments`, `self.configuration.build_compose_command`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `scripts.cramployer.commands.DeploymentCommand.execute`
- Polymorphic/dynamic production references: `scripts/cramployer/commands.py:140 (EnvironmentSetup.execute)`

### Class `DevelopmentShell`

**Source:** [`scripts/cramployer/commands.py:L87-L93`](../../../../../../scripts/cramployer/commands.py#L87-L93) | **Bases:** `ContainerCommand` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Open an interactive shell or execute supplied application arguments.

#### `DevelopmentShell.build_arguments`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`scripts/cramployer/commands.py:L92-L93`](../../../../../../scripts/cramployer/commands.py#L92-L93) (2 LOC)

```python
def build_arguments(self, *, arguments: tuple[str, ...]) -> list[str]
```

**Explanation (Inherited from `scripts.cramployer.commands.ContainerCommand.build_arguments`):** Build the command arguments executed inside the container.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `arguments`: `tuple[str, ...]`

**Returns:** `list[str]` — Returns `list(arguments) or [Executable.BASH]`.

**Implementation Details:**
- Key calls: `list`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (scripts.cramployer.commands.ContainerCommand.build_arguments) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `scripts.cramployer.commands.ContainerCommand.build_arguments`

### Class `RobotWorkspaceBuild`

**Source:** [`scripts/cramployer/commands.py:L97-L103`](../../../../../../scripts/cramployer/commands.py#L97-L103) | **Bases:** `ContainerCommand` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

Build the shared ROS development workspace.

#### `RobotWorkspaceBuild.build_arguments`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`scripts/cramployer/commands.py:L102-L103`](../../../../../../scripts/cramployer/commands.py#L102-L103) (2 LOC)

```python
def build_arguments(self, *, arguments: tuple[str, ...]) -> list[str]
```

**Explanation (Inherited from `scripts.cramployer.commands.ContainerCommand.build_arguments`):** Build the command arguments executed inside the container.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `arguments`: `tuple[str, ...]`

**Returns:** `list[str]` — Returns `[Executable.BASH, DeploymentName.ROBOT_WORKSPACE_SCRIPT]`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (scripts.cramployer.commands.ContainerCommand.build_arguments) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `scripts.cramployer.commands.ContainerCommand.build_arguments`

### Class `InterfaceGeneration`

**Source:** [`scripts/cramployer/commands.py:L107-L113`](../../../../../../scripts/cramployer/commands.py#L107-L113) | **Bases:** `ContainerCommand` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

Regenerate the checkout's ORM interfaces.

#### `InterfaceGeneration.build_arguments`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`scripts/cramployer/commands.py:L112-L113`](../../../../../../scripts/cramployer/commands.py#L112-L113) (2 LOC)

```python
def build_arguments(self, *, arguments: tuple[str, ...]) -> list[str]
```

**Explanation (Inherited from `scripts.cramployer.commands.ContainerCommand.build_arguments`):** Build the command arguments executed inside the container.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `arguments`: `tuple[str, ...]`

**Returns:** `list[str]` — Returns `[Executable.PYTHON, DeploymentName.INTERFACE_GENERATOR]`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (scripts.cramployer.commands.ContainerCommand.build_arguments) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `scripts.cramployer.commands.ContainerCommand.build_arguments`

### Class `EnvironmentSetup`

**Source:** [`scripts/cramployer/commands.py:L118-L261`](../../../../../../scripts/cramployer/commands.py#L118-L261) | **Bases:** `DeploymentCommand` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 7 test

Build images, prepare sources, and initialize the development workspace.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `authorize_desktop` | `bool` | `field(default=True, init=False)` | Authorize desktop forwarding before running setup containers. |
| `base_image_directory` | `Path` | `Path('.github/docker')` | ROS image build context relative to the editable checkout. |

#### `EnvironmentSetup.execute`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`scripts/cramployer/commands.py:L133-L148`](../../../../../../scripts/cramployer/commands.py#L133-L148) (16 LOC)

```python
def execute(self, *, arguments: tuple[str, ...]) -> int
```

**Explanation:** End-to-end Cramployer environment bootstrap command (`./cramployer setup`) that provisions a complete local Docker development workspace from scratch or updates an existing one. Sequentially calls `prepare_checkout` (cloning if `.git` is absent), `build_base_image` (`cramployer-base:local`), `prepare_sources` (seeding or diff-warning host ROS sources), `build_development_image` (`cramployer:local`), and `check_native_extension` (running the `krrood-random-events` native pytest smoke test), then executes `RobotWorkspaceBuild` and `InterfaceGeneration` in temporary containers (returning early if either fails) before printing completion guidance and returning `ExitStatus.SUCCESS`.

**Inherited Contract (`scripts.cramployer.commands.DeploymentCommand.execute`):** Run the action and return its process exit status.

**Parameters:**
- `arguments`: `tuple[str, ...]`

**Returns:** `int`

**Implementation Details:**
- Key calls: `print`, `command_type(configuration=self.configuration).execute`, `command_type`, `self.check_native_extension`, `self.build_development_image`, `self.prepare_sources`, `self.build_base_image`, `self.prepare_checkout`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `scripts.cramployer.commands.DeploymentCommand.execute`
- Polymorphic/dynamic production references: `scripts/cramployer/launch.py:95 (DeploymentLauncher.run)`

#### `EnvironmentSetup.prepare_checkout`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`scripts/cramployer/commands.py:L150-L168`](../../../../../../scripts/cramployer/commands.py#L150-L168) (19 LOC)

```python
def prepare_checkout(self) -> None
```

**Explanation:** Ensures an editable CRAM git checkout exists at `self.configuration.source_checkout` before building images. Returns immediately without touching existing repositories if `.git` already exists; otherwise creates parent directories and runs `git clone --branch <repository_branch> --recurse-submodules <repository_address> <source_checkout>`.

**Contract (Docstring):** Clone a missing checkout without changing an existing one.

**Returns:** `None`

**Implementation Details:**
- Key calls: `configuration.run`, `str`, `configuration.source_checkout.parent.mkdir`, `(configuration.source_checkout / FileName.GIT_METADATA).exists`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within root (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `scripts/cramployer/commands.py:134 (EnvironmentSetup.execute)`

#### `EnvironmentSetup.build_base_image`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`scripts/cramployer/commands.py:L170-L190`](../../../../../../scripts/cramployer/commands.py#L170-L190) (21 LOC)

```python
def build_base_image(self) -> None
```

**Explanation:** Builds the shared `cramployer-base:local` ROS base Docker image from `<source_checkout>/.github/docker`. First verifies via `Path.resolve(strict=True)` that both `.github/docker/Dockerfile` and `scripts/install_dependencies.sh` exist in the editable checkout, then invokes `docker build --tag cramployer-base:local <context>` through `self.configuration.run`.

**Contract (Docstring):** Build the shared ROS base image from the selected checkout.

**Returns:** `None`

**Implementation Details:**
- Key calls: `configuration.run`, `str`, `required_path.resolve`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within root (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `scripts/cramployer/commands.py:135 (EnvironmentSetup.execute)`
- Test references: `test/cramployer_test/test_exit_status.py:128 (test_setup_image_build_still_raises_on_failure)`, `test/cramployer_test/test_launcher_validation.py:48 (test_setup_requires_the_shared_installer)`

#### `EnvironmentSetup.prepare_sources`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`scripts/cramployer/commands.py:L192-L209`](../../../../../../scripts/cramployer/commands.py#L192-L209) (18 LOC)

```python
def prepare_sources(self) -> None
```

**Explanation:** Initializes or validates the host-side editable ROS workspace source tree (`robot_workspace_sources`) inside a `SourceContainer` context backed by `cramployer-base:local`. Creates the directory if missing, populates it via `container.copy_sources()` when empty, and when non-empty runs `container.matches_sources()`—printing a non-destructive drift warning to `stderr` if local ROS sources differ from the base image's archive while preserving local edits.

**Contract (Docstring):** Seed empty ROS sources and warn when preserved sources differ from the image.

**Returns:** `None`

**Implementation Details:**
- Key calls: `SourceContainer`, `any`, `self.configuration.robot_workspace_sources.iterdir`, `container.copy_sources`, `container.matches_sources`, `print`, `self.configuration.robot_workspace_sources.mkdir`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within root (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `scripts/cramployer/commands.py:136 (EnvironmentSetup.execute)`
- Test references: `test/cramployer_test/test_source_container.py:109 (test_setup_warns_when_image_sources_differ_without_overwriting_host)`, `test/cramployer_test/test_source_container.py:130 (test_setup_does_not_warn_for_identical_sources)`

#### `EnvironmentSetup.build_development_image`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`scripts/cramployer/commands.py:L211-L236`](../../../../../../scripts/cramployer/commands.py#L211-L236) (26 LOC)

```python
def build_development_image(self) -> None
```

**Explanation:** Builds the user-tailored `cramployer:local` Docker image from `scripts/cramployer/Dockerfile` using `docker buildx build --load`. Passes the editable CRAM checkout as the named build context `repository=<source_checkout>` (allowing Dockerfile bind mounts without copying the whole repo into the build context) and forwards `HOST_UID`, `HOST_GID`, `TORCH_MODE`, `CI_PACKAGES`, and `WORKSPACE_EXTRAS` as `--build-arg` values before running the build via `self.configuration.run`.

**Contract (Docstring):** Build the development image with host ownership and dependency selections.

**Returns:** `None`

**Implementation Details:**
- Key calls: `configuration.run`, `command.append`, `str`, `selections.items`, `command.extend`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within root (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `scripts/cramployer/commands.py:137 (EnvironmentSetup.execute)`

#### `EnvironmentSetup.check_native_extension`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`scripts/cramployer/commands.py:L238-L261`](../../../../../../scripts/cramployer/commands.py#L238-L261) (24 LOC)

```python
def check_native_extension(self) -> None
```

**Explanation:** Post-build verification step executed by `EnvironmentSetup.execute` after building `cramployer:local` to confirm native extensions (specifically `krrood-random-events`) load properly when the editable checkout is bind-mounted over `/workspace/cram`. Spawns a temporary Compose container running `python -m pytest -c /dev/null --noconftest -p no:cacheprovider /workspace/cram/test/cramployer_test/test_native_extension.py -q`, bypassing repo-wide pytest configuration and cache writes.

**Contract (Docstring):** Verify native extension availability with editable source mounted.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.configuration.run`, `command.extend`, `self.configuration.build_compose_command`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within root (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `scripts/cramployer/commands.py:138 (EnvironmentSetup.execute)`

### Class `RootShell`

**Source:** [`scripts/cramployer/commands.py:L266-L330`](../../../../../../scripts/cramployer/commands.py#L266-L330) | **Bases:** `DeploymentCommand` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Attach a privileged shell to a selected running development container.

#### `RootShell.execute`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`scripts/cramployer/commands.py:L271-L330`](../../../../../../scripts/cramployer/commands.py#L271-L330) (60 LOC)

```python
def execute(self, *, arguments: tuple[str, ...]) -> int
```

**Explanation:** Implements `./cramployer root-shell [CONTAINER]` to attach an interactive privileged `root` Bash shell to an already-running Cramployer development container. Validates at most one positional argument, queries `docker ps` filtered by the Compose project label and `service=cram` label, handles three failure modes cleanly with `stderr` hints (no running containers -> `UNAVAILABLE`, multiple running containers without an explicit name -> `INVALID_SELECTION`, or unknown container name -> `INVALID_SELECTION`), and executes `docker exec --interactive --tty --user root <container> bash --rcfile /deployment/environment.sh -i`.

**Inherited Contract (`scripts.cramployer.commands.DeploymentCommand.execute`):** Run the action and return its process exit status.

**Parameters:**
- `arguments`: `tuple[str, ...]`

**Returns:** `int`

**Implementation Details:**
- Key calls: `configuration.run`, `print`, `'\n'.join`, `next`, `iter`, `len`, `result.stdout.strip().splitlines`, `result.stdout.strip`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `scripts.cramployer.commands.DeploymentCommand.execute`
- Polymorphic/dynamic production references: `scripts/cramployer/commands.py:140 (EnvironmentSetup.execute)`, `scripts/cramployer/launch.py:95 (DeploymentLauncher.run)`

### Class `ConfigurationDisplay`

**Source:** [`scripts/cramployer/commands.py:L335-L347`](../../../../../../scripts/cramployer/commands.py#L335-L347) | **Bases:** `DeploymentCommand` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Show the resolved development service configuration.

#### `ConfigurationDisplay.execute`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`scripts/cramployer/commands.py:L340-L347`](../../../../../../scripts/cramployer/commands.py#L340-L347) (8 LOC)

```python
def execute(self, *, arguments: tuple[str, ...]) -> int
```

**Explanation:** Implements `./cramployer config` by running `docker compose --env-file .env -f ... config` through `self.configuration.run(..., check=False)` with all enabled hardware Compose override files (`compose.nvidia.yaml`, `compose.gui.yaml`) already composed into `self.configuration.compose_files`, allowing developers to inspect the fully resolved Docker Compose YAML.

**Inherited Contract (`scripts.cramployer.commands.DeploymentCommand.execute`):** Run the action and return its process exit status.

**Parameters:**
- `arguments`: `tuple[str, ...]`

**Returns:** `int`

**Implementation Details:**
- Key calls: `self.configuration.run`, `self.configuration.build_compose_command`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `scripts.cramployer.commands.DeploymentCommand.execute`
- Polymorphic/dynamic production references: `scripts/cramployer/commands.py:140 (EnvironmentSetup.execute)`, `scripts/cramployer/launch.py:95 (DeploymentLauncher.run)`

### Class `UsageDisplay`

**Source:** [`scripts/cramployer/commands.py:L351-L366`](../../../../../../scripts/cramployer/commands.py#L351-L366) | **Bases:** `DeploymentCommand` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 0 test

Show the launcher's public command usage.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `help_file` | `Path` | `Path('command-help.txt')` | Usage document relative to the deployment directory. |

#### `UsageDisplay.execute`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`scripts/cramployer/commands.py:L361-L366`](../../../../../../scripts/cramployer/commands.py#L361-L366) (6 LOC)

```python
def execute(self, *, arguments: tuple[str, ...]) -> int
```

**Explanation:** Implements `./cramployer help` (as well as `-h`, `--help`, and no-argument invocation) by reading `command-help.txt` from `self.configuration.deployment_directory`, printing it verbatim to stdout, and returning `ExitStatus.SUCCESS`.

**Inherited Contract (`scripts.cramployer.commands.DeploymentCommand.execute`):** Run the action and return its process exit status.

**Parameters:**
- `arguments`: `tuple[str, ...]`

**Returns:** `int`

**Implementation Details:**
- Key calls: `print`, `(self.configuration.deployment_directory / self.help_file).read_text`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `scripts.cramployer.commands.DeploymentCommand.execute`
- Polymorphic/dynamic production references: `scripts/cramployer/commands.py:140 (EnvironmentSetup.execute)`, `scripts/cramployer/launch.py:95 (DeploymentLauncher.run)`
