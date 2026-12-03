[Master Index](../../../../README.md) / [Package Guide (`root`)](../../../README.md)

# Module `scripts.cramployer.features`

- **Source:** [`scripts/cramployer/features.py`](../../../../../../scripts/cramployer/features.py) (179 lines)
- **Package / Subpackage:** `root/scripts`
- **Definitions:** 3 classes, 0 top-level functions, 8 total functions/methods (8 active, 0 test-only, 0 unreferenced)

## Overview

Composable hardware-access features (`ContainerFeature` hierarchy) attached to Cramployer deployments based on `ENABLE_NVIDIA` and `ENABLE_GUI` environment flags. `NvidiaAccess` appends `compose.nvidia.yaml` to expose GPU capabilities, while `GraphicalAccess` appends `compose.gui.yaml`, restores cached `DISPLAY` values from `.state/display`, and when desktop authorization is requested, uses host `xauth` to rewrite active X11 cookies with wildcard family prefix `ffff` into a `0o600` private `.state/Xauthority` file mounted into containers.

> **Module docstring:** Independent hardware features composed into a development environment.

## Contents

- **Classes:** [`ContainerFeature`](#class-containerfeature) (3 methods), [`NvidiaAccess`](#class-nvidiaaccess) (2 methods), [`GraphicalAccess`](#class-graphicalaccess) (3 methods)

## Classes

### Class `ContainerFeature`

**Source:** [`scripts/cramployer/features.py:L30-L58`](../../../../../../scripts/cramployer/features.py#L30-L58) | **Bases:** `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 2 test

Add container configuration and prepare its required host resources.

#### `ContainerFeature.configure`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`scripts/cramployer/features.py:L35-L44`](../../../../../../scripts/cramployer/features.py#L35-L44) (10 LOC)

```python
def configure(self, *, configuration: DeploymentSettings, authorize_desktop: bool) -> None
```

**Explanation:** Template method invoked by `DeploymentLauncher.run` for each enabled hardware feature (`NvidiaAccess`, `GraphicalAccess`). Appends the feature's Compose override path (`self.select_compose_file()`) to `configuration.compose_files` and then runs `self.prepare_environment(configuration=configuration, authorize_desktop=authorize_desktop)` to provision any host-side prerequisites required by the selected command.

**Contract (Docstring):** Select the feature's Compose override and prepare its host environment.

**Parameters:**
- `configuration`: `DeploymentSettings`
- `authorize_desktop`: `bool`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.prepare_environment`, `configuration.compose_files.append`, `self.select_compose_file`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 4)
- Polymorphic/dynamic production references: `scripts/cramployer/launch.py:91 (DeploymentLauncher.run)`
- Test references: `test/cramployer_test/test_launcher_features.py:90 (test_graphical_access_restores_saved_display)`, `test/cramployer_test/test_launcher_features.py:100 (test_graphical_access_requires_a_display)`, `test/cramployer_test/test_launcher_features.py:116 (test_graphical_access_copies_private_authorization)`, `test/cramployer_test/test_launcher_features.py:143 (test_graphical_access_rejects_an_empty_cookie)`

#### `ContainerFeature.select_compose_file`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`scripts/cramployer/features.py:L47-L50`](../../../../../../scripts/cramployer/features.py#L47-L50) (4 LOC)

```python
@abstractmethod
def select_compose_file(self) -> Path
```

**Explanation:** Select the Compose override supplying this feature.

**Returns:** `Path`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within root (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `scripts.cramployer.features.NvidiaAccess.select_compose_file`, `scripts.cramployer.features.GraphicalAccess.select_compose_file`
- Intra-package callers: `scripts/cramployer/features.py:41 (ContainerFeature.configure)`

#### `ContainerFeature.prepare_environment`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`scripts/cramployer/features.py:L53-L58`](../../../../../../scripts/cramployer/features.py#L53-L58) (6 LOC)

```python
@abstractmethod
def prepare_environment(self, *, configuration: DeploymentSettings, authorize_desktop: bool) -> None
```

**Explanation:** Prepare host resources required by this feature and command.

**Parameters:**
- `configuration`: `DeploymentSettings`
- `authorize_desktop`: `bool`

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within root (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `scripts.cramployer.features.NvidiaAccess.prepare_environment`, `scripts.cramployer.features.GraphicalAccess.prepare_environment`
- Intra-package callers: `scripts/cramployer/features.py:42 (ContainerFeature.configure)`

### Class `NvidiaAccess`

**Source:** [`scripts/cramployer/features.py:L63-L79`](../../../../../../scripts/cramployer/features.py#L63-L79) | **Bases:** `ContainerFeature` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Expose NVIDIA compute and graphics capabilities to development containers.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `compose_file` | `Path` | `Path('compose.nvidia.yaml')` | Compose override exposing NVIDIA devices. |

#### `NvidiaAccess.select_compose_file`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`scripts/cramployer/features.py:L73-L74`](../../../../../../scripts/cramployer/features.py#L73-L74) (2 LOC)

```python
def select_compose_file(self) -> Path
```

**Explanation (Inherited from `scripts.cramployer.features.ContainerFeature.select_compose_file`):** Select the Compose override supplying this feature.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `Path` — Returns `self.compose_file`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (scripts.cramployer.features.ContainerFeature.select_compose_file) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `scripts.cramployer.features.ContainerFeature.select_compose_file`

#### `NvidiaAccess.prepare_environment`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`scripts/cramployer/features.py:L76-L79`](../../../../../../scripts/cramployer/features.py#L76-L79) (4 LOC)

```python
def prepare_environment(self, *, configuration: DeploymentSettings, authorize_desktop: bool) -> None
```

**Explanation (Inherited from `scripts.cramployer.features.ContainerFeature.prepare_environment`):** Prepare host resources required by this feature and command.

No-op / placeholder implementation (`pass`, `...`, or `NotImplementedError`).

**Parameters:**
- `configuration`: `DeploymentSettings`
- `authorize_desktop`: `bool`

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (scripts.cramployer.features.ContainerFeature.prepare_environment) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `scripts.cramployer.features.ContainerFeature.prepare_environment`

### Class `GraphicalAccess`

**Source:** [`scripts/cramployer/features.py:L83-L179`](../../../../../../scripts/cramployer/features.py#L83-L179) | **Bases:** `ContainerFeature` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 6 test

Forward X11 windows with a private copy of the desktop authorization cookie.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `compose_file` | `Path` | `Path('compose.gui.yaml')` | Compose override forwarding graphical applications. |
| `display_file` | `Path` | `Path('.state/display')` | Saved display selection for subsequent commands. |
| `authority_file` | `Path` | `Path('.state/Xauthority')` | Private desktop authorization file mounted into containers. |
| `file_permissions` | `int` | `384` | Permissions limiting authorization files to the host user. |
| `authorization_family` | `str` | `'ffff'` | Address-family prefix for container desktop authorization cookies. |

#### `GraphicalAccess.select_compose_file`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`scripts/cramployer/features.py:L113-L114`](../../../../../../scripts/cramployer/features.py#L113-L114) (2 LOC)

```python
def select_compose_file(self) -> Path
```

**Explanation (Inherited from `scripts.cramployer.features.ContainerFeature.select_compose_file`):** Select the Compose override supplying this feature.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `Path` — Returns `self.compose_file`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (scripts.cramployer.features.ContainerFeature.select_compose_file) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `scripts.cramployer.features.ContainerFeature.select_compose_file`

#### `GraphicalAccess.prepare_environment`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`scripts/cramployer/features.py:L116-L125`](../../../../../../scripts/cramployer/features.py#L116-L125) (10 LOC)

```python
def prepare_environment(self, *, configuration: DeploymentSettings, authorize_desktop: bool) -> None
```

**Explanation (Inherited from `scripts.cramployer.features.ContainerFeature.prepare_environment`):** Prepare host resources required by this feature and command.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `configuration`: `DeploymentSettings`
- `authorize_desktop`: `bool`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.authorize_display`, `environment.get`, `display_file.is_file`, `display_file.read_text().strip`, `display_file.read_text`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (scripts.cramployer.features.ContainerFeature.prepare_environment) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `scripts.cramployer.features.ContainerFeature.prepare_environment`

#### `GraphicalAccess.authorize_display`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`scripts/cramployer/features.py:L127-L179`](../../../../../../scripts/cramployer/features.py#L127-L179) (53 LOC)

```python
def authorize_display(self, *, configuration: DeploymentSettings) -> None
```

**Explanation:** Prepares a container-safe X11 authentication file so GUI tools inside Docker can connect to the host X server without exposing the user's full `~/.Xauthority`. Verifies `DISPLAY` is set and `xauth` exists on `PATH` (raising `DesktopUnavailable(MISSING_PREREQUISITES)` otherwise), reads cookies via `xauth nlist <DISPLAY>` (raising `DesktopUnavailable(MISSING_COOKIE)` if empty), creates `.state/Xauthority` locked to `0o600` permissions, rewrites every cookie's address-family prefix to `ffff` (wildcard family for container network namespaces), merges them via `xauth -f ... nmerge -`, and persists the active `DISPLAY` into `.state/display` (`0o600`) for subsequent commands.

**Contract (Docstring):** Copy the active desktop cookie into a private container authorization file.

**Parameters:**
- `configuration`: `DeploymentSettings`

**Returns:** `None`

**Implementation Details:**
- Key calls: `display_file.write_text`, `display_file.chmod`, `display_file.touch`, `configuration.run`, `str`, `'\n'.join`, `len`, `authorization.splitlines`, `authority_file.chmod`, `authority_file.touch` (+5 more)
- Raises: `DesktopUnavailable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within root (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `scripts/cramployer/features.py:125 (GraphicalAccess.prepare_environment)`
