[Master Index](../../../../README.md) / [Package Guide (`root`)](../../../README.md)

# Module `scripts.cramployer.installation`

- **Source:** [`scripts/cramployer/installation.py`](../../../../../../scripts/cramployer/installation.py) (150 lines)
- **Package / Subpackage:** `root/scripts`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 3 classes, 0 top-level functions, 3 total functions/methods (3 active, 0 test-only, 0 unreferenced)

## Overview

Container-build CLI entry point (`python -m scripts.cramployer.installation`) copied into `/deployment/scripts/cramployer/` inside the Cramployer `Dockerfile` to validate and install CRAM dependencies inside the image. `Installation` parses positional CLI arguments (`repository`, `dependency_source`, `additional_packages`, `workspace_extras`), validates `TORCH_MODE` and `CI_PACKAGES` against `DependencySource` and `OptionalPackage`, resolves and validates `package:extra` workspace extras via `WorkspaceFeature`, emits shell commands invoking `scripts/install_dependencies.sh` followed by `uv sync --active --inexact`, and executes them under `bash -e -o pipefail`.

> **Module docstring:** Install a checkout through the shared dependency script and selected extras.

## Contents

- **Classes:** [`ArgumentName`](#class-argumentname) (0 methods), [`ArgumentCardinality`](#class-argumentcardinality) (0 methods), [`Installation`](#class-installation) (3 methods)

## Classes

### Class `ArgumentName`

**Source:** [`scripts/cramployer/installation.py:L35-L45`](../../../../../../scripts/cramployer/installation.py#L35-L45) | **Bases:** `StrEnum` | **Class references:** 4 prod, 0 test

Positional installation arguments.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ArgumentCardinality`

**Source:** [`scripts/cramployer/installation.py:L48-L52`](../../../../../../scripts/cramployer/installation.py#L48-L52) | **Bases:** `StrEnum` | **Class references:** 2 prod, 0 test

Cardinality of optional positional command-line selections.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Installation`

**Source:** [`scripts/cramployer/installation.py:L57-L145`](../../../../../../scripts/cramployer/installation.py#L57-L145) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 21 test

Install shared workspace dependencies and selected optional features.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `repository` | `Path` | *(required)* | Checkout containing the shared dependency installation script. |
| `dependency_source` | `str` | *(required)* | Requested source for PyTorch dependencies. |
| `additional_packages` | `tuple[str, ...]` | `(OptionalPackage.ROBOKUDO,)` | Packages whose optional dependencies are installed. |
| `workspace_extras` | `tuple[str, ...]` | `()` | Optional dependency selections in package:extra form. |

#### `Installation.from_arguments`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`scripts/cramployer/installation.py:L70-L97`](../../../../../../scripts/cramployer/installation.py#L70-L97) (28 LOC)

```python
@classmethod
def from_arguments(class_type, *, arguments: Sequence[str]) -> Self
```

**Explanation:** CLI argument parser classmethod invoked by `scripts/cramployer/installation.py`'s `__main__` block during Docker image builds. Uses `argparse` to read positional `repository` (resolved to an absolute `Path`), `dependency_source` (restricted to `DependencySource` members `default`/`cpu`), optional comma-separated `additional_packages` (defaulting to `robokudo`), and optional comma-separated `workspace_extras` (defaulting to empty), filtering empty tokens and returning a configured `Installation` instance.

**Contract (Docstring):** Parse the checkout and dependency selections supplied on the command line.

**Parameters:**
- `class_type`
- `arguments`: `Sequence[str]`

**Returns:** `Self`

**Implementation Details:**
- Key calls: `class_type`, `configuration.repository.resolve`, `tuple`, `filter`, `configuration.additional_packages.split`, `configuration.workspace_extras.split`, `parser.parse_args`, `parser.add_argument`, `list`, `argparse.ArgumentParser`

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `scripts/cramployer/installation.py:150 (<module>)`
- Test references: `test/cramployer_test/test_installation_arguments.py:32 (test_argument_defaults_select_optional_vision_dependencies)`, `test/cramployer_test/test_installation_arguments.py:46 (test_argument_selections_preserve_package_order)`

#### `Installation.build_commands`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`scripts/cramployer/installation.py:L99-L130`](../../../../../../scripts/cramployer/installation.py#L99-L130) (32 LOC)

```python
def build_commands(self) -> str
```

**Explanation:** Validates installation parameters and generates the newline-joined shell script executed inside the Cramployer development image. Verifies `dependency_source` against `DependencySource` (`InvalidDependencySource`), verifies `additional_packages` against `OptionalPackage` (`UnsupportedPackages`), strictly resolves `scripts/install_dependencies.sh` inside `self.repository`, constructs the deduplicated shell-quoted `bash <installer> <dependency_source> <packages>` command, and—when `workspace_extras` are requested—parses root `pyproject.toml` via `Workspace.from_json`, validates each `package:extra` via `WorkspaceFeature.from_selection`, and appends each extra's `uv sync --active --inexact` command.

**Contract (Docstring):** Build validated dependency installation commands for the checkout.

**Returns:** `str`

**Implementation Details:**
- Key calls: `'\n'.join`, `Workspace.from_json`, `tomllib.loads`, `(self.repository / FileName.PROJECT).read_text`, `WorkspaceFeature.from_selection`, `commands.extend`, `extra.build_commands`, `shlex.join`, `str`, `','.join` (+7 more)
- Raises: `InvalidDependencySource`; `UnsupportedPackages`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within root (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 9)
- Intra-package callers: `scripts/cramployer/installation.py:141 (Installation.install)`
- Test references: `test/cramployer_test/test_installation.py:44 (test_installation_calls_shared_script)`, `test/cramployer_test/test_installation.py:58 (test_missing_shared_installer_fails_before_installation)`, `test/cramployer_test/test_installation.py:69 (test_installation_blocks_have_valid_shell_syntax)`, `test/cramployer_test/test_installation.py:103 (test_installation_passes_optional_packages)`, `test/cramployer_test/test_installation.py:116 (test_unknown_additional_package_is_rejected)` (+4 more)

#### `Installation.install`

- **Kind:** `method` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`scripts/cramployer/installation.py:L132-L145`](../../../../../../scripts/cramployer/installation.py#L132-L145) (14 LOC)

```python
def install(self) -> None
```

**Explanation:** Executes the shell commands produced by `self.build_commands()` inside `self.repository` via `subprocess.run(["bash", "-e", "-o", "pipefail", "-c", ...], cwd=self.repository, check=True)`. Invoked directly during `scripts/cramployer/Dockerfile` build to install all workspace dependencies and optional extras into the container's `/opt/ros/cram-env` virtual environment with fail-fast pipeline semantics.

**Contract (Docstring):** Install selected dependencies in the active environment.

**Returns:** `None`

**Implementation Details:**
- Key calls: `subprocess.run`, `self.build_commands`

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `scripts/cramployer/installation.py:150 (<module>)`
- Test references: `test/cramployer_test/test_installation.py:82 (test_installation_runs_in_the_selected_checkout)`, `test/cramployer_test/test_installation_checkout.py:29 (test_installation_accepts_arbitrary_checkout_names)`, `test/cramployer_test/test_installation_checkout.py:45 (test_installation_preserves_unrelated_sibling_directory)`
