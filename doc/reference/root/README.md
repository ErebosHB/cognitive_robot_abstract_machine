[Master Index](../README.md)

# Root Monorepo Orchestration, CI Tooling, Cramployer & Live-Session Scripts

## 1. Overview & Role in CRAM

The root orchestration layer (`wg01_root`) coordinates build, test, release, deployment, governance, and interactive debugging workflows across the entire `cognitive_robot_abstract_machine` monorepo. Unlike domain libraries (`krrood`, `semantic_digital_twin`, `cramph`, `giskardpy`, `coraplex`, `segmind`, `robokudo`, `experiments`), these modules do not model robots, physics, or plans directly—instead, they wire the multi-package `uv` workspace together so fresh checkouts, CI runners, Docker environments, and agent-assisted development sessions behave deterministically.

This layer spans four subpackage areas totaling **29 Python modules** (**27 substantive modules** plus `cognitive_robot_abstract_machine/__init__.py` and `_version.py`) and **168 callables**:

| Area | Location | Primary Responsibility |
| --- | --- | --- |
| **Core Checkout Package** | `cognitive_robot_abstract_machine/` | ORMatic interface registry, AST dependency discovery, single-interpreter batch regeneration, load-time ORM import rule checker, canonical repository paths, PR change-kind labels, and checkout exceptions. |
| **Repository Rules & Skills** | `agent_rules.py`, `agent_skills.py` | Declarative rule and Claude skill specifications compiled by `krrood agents-md` and `krrood skills` into `AGENTS.md` and `.claude/skills/<name>/SKILL.md`. |
| **Workspace, CI & Deployment Scripts** | `scripts/` & `scripts/cramployer/` | ORM regeneration CLI, CI change-impact matrix selection, isolated per-library pytest runner, standalone distribution import verification, root `VERSION` synchronization, and the dependency-free **Cramployer** Docker development launcher/installer. |
| **Interactive Live-Session Tooling** | `.claude/skills/cram-live-session/` | SSH-multiplexed host controller (`live_kernel.py`), container-side Jupyter ZMQ cell runner (`perform_cells.py`), kernel bootstrap script (`start_session.sh`), and the RoboCasa PR2 simulation session template (`robocasa_session.py`). |

---

## 2. Architecture & Subsystems

```mermaid
flowchart TD
    subgraph Governance["Governance & Code Generation"]
        AR["agent_rules.py"]
        AS["agent_skills.py"]
        PRL["pull_request_labels.py"]
        RF["repository_files.py"]
        OII["orm_interface_imports.py"]
        AR --> PRL
        AR --> RF
        AR --> OII
    end

    subgraph ORM["ORMatic Interface Pipeline"]
        REG["scripts/regenerate_all_orm.py"]
        OI["cognitive_robot_abstract_machine/orm_interfaces.py"]
        OG["cognitive_robot_abstract_machine/orm_generation.py"]
        EXC["cognitive_robot_abstract_machine/exceptions.py"]
        TESTHOOK["test/orm_interface_build.py"]
        REG --> OI
        TESTHOOK --> OI
        OI --> OG
        OI --> EXC
    end

    subgraph CI["CI, Release & Packaging Scripts"]
        SEL["scripts/select_continuous_integration_jobs.py"]
        RUN["scripts/run_library_tests.py"]
        IMP["scripts/import_distribution_modules.py"]
        SYN["scripts/sync_version.py"]
        SEL --> RF
        RUN --> RF
    end

    subgraph Cramployer["Cramployer Docker Deployment"]
        LAUNCH["scripts/cramployer/launch.py"]
        SET["settings.py & launcher_vocabulary.py"]
        CMD["commands.py"]
        FEAT["features.py (NVIDIA / X11)"]
        SRC["source_container.py & source_tree.py"]
        INST["installation.py & workspace.py (in Dockerfile)"]
        LAUNCH --> SET
        LAUNCH --> CMD
        LAUNCH --> FEAT
        CMD --> SRC
        CMD -. "docker buildx" .-> INST
        CMD -. "orm-build" .-> REG
    end

    subgraph LiveSession["Interactive CRAM Live Session (.claude)"]
        LK["live_kernel.py (Host SSH CLI)"]
        PC["perform_cells.py (Container ZMQ Client)"]
        TPL["templates/robocasa_session.py"]
        LK -. "SSH + docker exec -d + exchange dir" .-> PC
        LK -. "start (--raw)" .-> TPL
    end

    PreCommit["Pre-commit & GitHub Actions"] --> AR
    PreCommit --> AS
    PreCommit --> SYN
    PreCommit --> SEL
    PreCommit --> RUN
    PreCommit --> IMP
    PreCommit --> REG
```

### 2.1 Generated ORM Interface Orchestration (`orm_interfaces.py`, `orm_generation.py`, `orm_interface_imports.py`, `regenerate_all_orm.py`)

CRAM packages generate their SQLAlchemy/ORMatic persistence mappings into git-ignored `ormatic_interface.py` files rather than committing generated code. Because fresh checkouts contain no ORM interfaces and downstream packages build their ORM schemas on top of upstream packages, four tightly coupled components manage their lifecycle:

1. **Registry & Static Dependency Discovery (`orm_interfaces.py`)**: `WORKSPACE_ORM_INTERFACES` registers all seven `OrmPackage` entries (`krrood.probabilistic_models`, `semantic_digital_twin`, `cramph`, `segmind`, `giskardpy`, `coraplex`, `experiments`). Each `OrmInterface.dependencies` property parses its package's `scripts/generate_orm.py` AST (`module_level_imports`) to find module-level `import <pkg>.orm.ormatic_interface` edges without executing code, and `WorkspaceOrmInterfaces.interfaces_in_build_order` topologically sorts the DAG while raising `UnorderableOrmInterfacesError` on cycles or missing workspace members:

```mermaid
flowchart LR
    PM["krrood.probabilistic_models"] --> SDT["semantic_digital_twin"]
    SDT --> CRAMPH["cramph"]
    CRAMPH --> SEGMIND["segmind"]
    CRAMPH --> GISK["giskardpy"]
    GISK --> CORA["coraplex"]
    CORA --> EXP["experiments"]
```

2. **Freshness Detection & Scoped Test Builds (`orm_interfaces.py` + `test/orm_interface_build.py`)**: `OrmInterface.is_outdated` compares the generated `ormatic_interface.py` mtime against `scripts/generate_orm.py`, all package `.py` modules (excluding `ormatic_interface.py`), and the mapping engine sources (`krrood/` and `cognitive_robot_abstract_machine/`). Per-package `test/*/conftest.py` modules invoke `test/orm_interface_build.py:regenerate_orm_interfaces(OrmPackage.<PKG>)` at collection time (on the pytest controller only, skipped on `pytest-xdist` workers). Under default `--orm-build=auto`, only the transitive dependency closure (`interfaces_needed_by_package`) is checked and rebuilt if outdated; `CRAM_ORM_BUILD=never` skips generation when interfaces are already built.
3. **Single-Interpreter Batch Runner (`orm_generation.py`)**: `WorkspaceOrmInterfaces.regenerate` deletes all target `ormatic_interface.py` files first (`remove()`), validates every generator exists (`require_generator()`), and spawns a single child process:
   `python -P -m cognitive_robot_abstract_machine.orm_generation <generator_1> ... <generator_n>`
   Passing `-P` keeps the working directory off `sys.path` so checkout directories cannot shadow installed distributions. Inside the child interpreter, `run_generator` runs each `generate_orm.py` sequentially via `runpy.run_path(..., run_name="__main__")` inside `chdir(generator.parent)` and `restored_root_logging()` so shared CRAM imports are paid only once while working directories and root logging levels stay isolated, followed by `importlib.invalidate_caches()` so downstream generators see newly generated files immediately. Structured `cram-orm-generator-started <pkg>` lines (`GeneratorStarted`) and `krrood` `ClassDiagramProgress` lines feed `GenerationOutput` to drive a `tqdm` `BuildProgress` bar (or direct terminal logs under `scripts/regenerate_all_orm.py --debug`).
4. **Load-Time Import Enforcement (`orm_interface_imports.py`)**: Because `ormatic_interface.py` does not exist on a fresh checkout, `ModuleLevelOrmInterfaceImportChecker` (wired into `agent_rules.py` and executed by `krrood check`) statically rejects any module-level import referencing `ormatic_interface` outside `generate_orm.py` scripts, requiring runtime imports inside functions or under `TYPE_CHECKING`.

### 2.2 Continuous Integration Job Selection, Test Execution & Import Verification

- **`scripts/select_continuous_integration_jobs.py`**: Invoked by `.github/workflows/ci.yml` to build the dynamic GitHub Actions test matrix. Reads `.github/continuous_integration_jobs.toml` via `krrood.development_tools.continuous_integration_jobs.ContinuousIntegrationJobLayout` and constructs `RepositoryTestSuite` from the `uv` workspace. Without `--since`, it schedules every test; with `--since <REVISION>`, it runs `git diff --name-only <REVISION> HEAD` and selects only tests affected by the changed paths, grouping `krrood` sub-distributions and fast packages into shared jobs (`krrood`, `small_packages`) while assigning larger frameworks dedicated jobs. Writes JSON to `$GITHUB_OUTPUT` under GitHub Actions or stdout locally.
- **`scripts/run_library_tests.py`**: Invoked inside `.github/workflows/ci_reusable.yml` with `--test-paths <JSON>`. Loads per-library environment variables from `.github/continuous_integration_jobs.toml` (e.g., `QT_QPA_PLATFORM=offscreen` for `krrood_probabilistic_models`, `MUJOCO_GL=egl` for `semantic_digital_twin`), runs each library in its own separate `pytest` process via `LibraryTests.run` without short-circuiting on earlier failures, and exits non-zero if any library failed.
- **`scripts/import_distribution_modules.py`**: Invoked by `.github/workflows/krrood-distributions.yml` inside isolated clean environments where only a single standalone `krrood-*` distribution and its declared dependencies are installed. Walks the distribution's `src/` tree (scoped to `[tool.krrood.core-boundary].core` when declared), calls `importlib.import_module` on every module, and fails if any import either raises due to an undeclared dependency or resolves back to the checkout directory instead of site-packages.

### 2.3 Monorepo Version Synchronization (`scripts/sync_version.py`)

`scripts/sync_version.py` treats the root `VERSION` file as the single source of truth for the entire `uv` workspace and runs automatically via the `sync-version` pre-commit hook (as well as `--check` mode for dry-run verification):

- **Package Discovery**: Scans the repository root and every member in `[tool.uv.workspace].members` (`Repository.package_directories`). Includes packages whose setuptools dynamic version points to a dedicated submodule (`has_version_module`, e.g., `_version.py`, deliberately avoiding `__init__.py`) and parent aggregator packages (`holds_other_packages`) declaring a static `[project].version`.
- **Two-Tier Version Pinning**: `Repository.release_directory` groups packages by their outermost non-root workspace directory. Sibling dependencies inside the same release directory (such as `krrood/*` sub-distributions) are pinned with `==version` (`VersionOperator.EXACTLY`), while dependencies across independently released packages are bounded with `>=version` (`VersionOperator.AT_LEAST`).
- **Format-Preserving Rewrites & `uv` Cache Invalidation**: Rewrites both `[project].dependencies` and `[project.optional-dependencies]` via scoped regexes (`replace_dependency`) preserving formatting, comments, quote style, sorted extras, and environment markers, while injecting `[tool.uv] cache-keys` containing `pyproject.toml`, `setup.py`, `setup.cfg`, and the package's `_version.py` so `uv` rebuilds metadata whenever the version changes.

### 2.4 Cramployer Docker Deployment (`scripts/cramployer/`)

**Cramployer** (`CRAM + deployer`) provisions reproducible ROS + CRAM Docker development environments with a strict **zero-third-party-dependency** design split across two execution boundaries:

1. **Host Launcher (`launch.py`, `settings.py`, `commands.py`, `features.py`, `source_container.py`, `source_tree.py`, `launcher_vocabulary.py`)**: Invoked by `./scripts/cramployer/cramployer`, which sources `.env`, exports `HOST_UID`/`HOST_GID`, and runs `python3 -m scripts.cramployer.launch <deployment_dir> [command ...]`. Runs using Python's standard library only (no `krrood` or `typing_extensions` required on the host). `DeploymentLauncher` instantiates a `DeploymentCommand` (`setup`, `shell`, `root-shell`, `ros-build`, `orm-build`, `config`, `help`/`-h`/`--help`) and composes enabled `ContainerFeature` modules (`NvidiaAccess` -> `compose.nvidia.yaml`; `GraphicalAccess` -> `compose.gui.yaml` + private `0o600` `.state/Xauthority` cookie rewriting with wildcard family `ffff` via host `xauth`). During `setup` (`EnvironmentSetup`), it clones missing checkouts, builds `cramployer-base:local`, uses the `SourceContainer` context manager (`docker create` / `docker cp | tar --no-same-owner` / `docker rm`) and SHA-256 `SourceTree` comparison to seed or diff-warn host ROS sources, builds `cramployer:local` via `docker buildx build --load --build-context repository=...`, verifies the compiled `krrood-random-events` native extension via an isolated pytest smoke test, builds the ROS workspace, and regenerates all ORM interfaces.
2. **Container-Build Installer (`installation.py`, `workspace.py`, `vocabulary.py`, `exceptions.py`)**: Copied into `/deployment/scripts/cramployer/` inside `scripts/cramployer/Dockerfile` and invoked via `python -m scripts.cramployer.installation /workspace/cram "$TORCH_MODE" "$CI_PACKAGES" "$WORKSPACE_EXTRAS"` *before* `krrood` or workspace packages exist. Because `krrood` is not installed yet, `InstallationError` subclasses `ValueError` rather than `DataclassException`. `Installation.build_commands` validates `TORCH_MODE` (`default`/`cpu`), `CI_PACKAGES` (`robokudo`/`semantic_digital_twin`), and `package:extra` selections against root and member `pyproject.toml` files (`Workspace`, `Package`, `WorkspaceFeature`), then executes `scripts/install_dependencies.sh` followed by `uv sync --active --inexact --package <pkg> --extra <extra>` under `bash -e -o pipefail`.

### 2.5 Repository Rules & Agent Skills (`agent_rules.py`, `agent_skills.py`, `pull_request_labels.py`, `repository_files.py`)

Rather than hand-editing Markdown policy docs that drift out of sync, the repository models its rules and skills in Python:
- `agent_rules.py` defines five `krrood.development_tools.agents.rule.Section` classes (`GeneratedORMInterfacesRules`, `KrroodIsolationRules`, `DomainSpecificConventionsRules`, `CramphIsolationRules`, `PullRequestLabelsRules`), interpolating `ChangeKindLabel` and `RepositoryFile` enums and attaching `ModuleLevelOrmInterfaceImportChecker`. Running `krrood agents-md` (enforced by pre-commit and `ci_reusable.yml`) regenerates `AGENTS.md`.
- `agent_skills.py` defines `CRAMLiveSessionSkill` (with `WorkingLoopRules`, `SettingUpRules`, and `PerformingStepsRules`), which `krrood skills` (enforced by pre-commit and `ci_reusable.yml`) compiles into `.claude/skills/cram-live-session/SKILL.md`.

### 2.6 Interactive CRAM Live-Session Kernel Tooling (`.claude/skills/cram-live-session/`)

Enables developers and AI agents to drive a persistent simulated CRAM robot (e.g., PR2 in a RoboCasa MuJoCo kitchen) cell-by-cell inside a remote Docker container with instant undo/snapshot/replay:

- **Host Controller (`scripts/live_kernel.py`)**: Runs locally with CLI options defaulting to `LIVE_*` environment variables (`LIVE_SERVER`, `LIVE_CONTAINER`, `LIVE_EXCHANGE_ON_SERVER`, etc.). Multiplexes all SSH traffic over one `ControlMaster` Unix socket (`~/.ssh/live-kernel-%C`, 10-minute `ControlPersist`). Launches container commands detached (`docker exec -d`) writing combined output plus a trailing `EXIT <status>` marker into a shared host/container exchange directory, avoiding `docker exec` attach hangs. `RunOutputFollower` tails the log over SSH using `selectors.DefaultSelector` to stream output in real time while enforcing a total `wait` timeout (`RunEndExitStatus.STILL_RUNNING = 3`) and a `silence` deadlock watchdog that checks container PID existence (`KERNEL_GONE = 4`) and samples `/proc/<pid>/stat` CPU ticks over 5 seconds (`DEADLOCKED = 2`). Exposes `start`, `perform [--cells A:B]`, `raw`, `wait`, `status`, and `interrupt` (`kill -INT`).
- **Kernel Bootstrap & Container Cell Runner (`scripts/start_session.sh`, `scripts/perform_cells.py`)**: `start_session.sh` sources `/entrypoint.sh`, sets `QT_QPA_PLATFORM=offscreen` and a virtual memory limit (`ulimit -v`), and starts `python -m ipykernel_launcher -f <session_dir>/kernel.json`. `perform_cells.py` connects via `jupyter_client.BlockingKernelClient`, streams `stream`, `execute_result`, `display_data`, and `error` IOPub messages through `KernelOutputLog`, and executes either raw files (`--raw`) or `# %% cell ...` slices (`experiments.live_session.cells.CellScript`) wrapped in `session.perform(cell=..., namespace=globals())`.
- **Session Template (`templates/robocasa_session.py`)**: Executed raw by `live_kernel.py start` to load RoboCasa `LAYOUT001`/`STYLE001`, spawn a `PR2`, start a headless stepped `MujocoSim`, define the interactive `run(*actions) -> PlanOutcome` statechart helper, and create `session = LiveSession(simulation=simulation)` with an initial `"composed"` checkpoint snapshot.

---

## 3. What Is Currently Used

### Usage Status Distribution (`wg01_root` Manifest)

Across all **168 callables** in `wg01_root`, **97.0%** (163/168) are statically classified as active, and inspection confirms the remaining 5 are also live via test infrastructure, interactive kernel execution, reflection, or typed collection iteration:

| Usage Status | Count | Meaning in `wg01_root` |
| --- | ---: | --- |
| `ACTIVE_INTRA_PACKAGE` | 90 | Core internal helpers and workflow steps called within the root scripts, ORM builder, Cramployer, and live-session controllers. |
| `ACTIVE_POLYMORPHIC_OVERRIDE` | 33 | Concrete `error_message`/`suggest_correction` implementations on exception dataclasses, `ContainerCommand.build_arguments`, `ContainerFeature` hooks, and `ModuleLevelOrmInterfaceImportChecker.violations`. |
| `ACTIVE_CROSS_PACKAGE` | 18 | Primary orchestration APIs consumed across scripts/modules (`WorkspaceOrmInterfaces.regenerate`, `OrmInterface.dependencies`/`is_outdated`/`require_generator`, `GeneratorStarted.from_line`, `DeploymentCommand.execute` hierarchy, `ContainerFeature.configure`, `SourceContainer.matches_sources`, `WorkspaceFeature.build_commands`, `VersionedPackage.pyproject_text`/`version_module_text`, `DependencyDeclaration.declared_specifiers`, `ManagedFile.is_outdated`). |
| `ACTIVE_ENTRY_POINT` | 12 | CLI `main()` entry points and launchers (`live_kernel.py`, `perform_cells.py`, `orm_generation.py`, `regenerate_all_orm.py`, `select_continuous_integration_jobs.py`, `run_library_tests.py`, `import_distribution_modules.py`, `sync_version.py`, `DeploymentLauncher.run`, `DeploymentSettings.run`, `Installation.from_arguments`, `Installation.install`). |
| `ACTIVE_FRAMEWORK_HOOK` | 10 | Dataclass `__post_init__`, context-manager `__enter__`/`__exit__`, exception `__str__`, and `CRAMLiveSessionSkill` `@classproperty` hooks. |
| `UNREFERENCED` | 3 | Statically unreferenced due to interactive, reflective, or loop-typed invocation (all 3 are live; see below). |
| `TEST_ONLY` | 2 | Actively invoked by the repository-wide pytest ORM build hook `test/orm_interface_build.py` (see below). |

### Active Execution Paths & Live Entry Points

1. **GitHub Actions CI Pipelines (`.github/workflows/`)**:
   - `ci.yml` -> `python scripts/select_continuous_integration_jobs.py [--since <sha>]` -> emits matrix JSON -> `ci_reusable.yml` -> `python cognitive_robot_abstract_machine/scripts/run_library_tests.py --test-paths "$TEST_PATHS"`.
   - `ci_reusable.yml` also runs `krrood agents-md` (reading `agent_rules.py`), `krrood skills` (reading `agent_skills.py`), and `krrood check` (invoking `ModuleLevelOrmInterfaceImportChecker`).
   - `krrood-distributions.yml` -> `"$INTERPRETER" scripts/import_distribution_modules.py "krrood/<dist>/src"`.
   - `examples_and_demos.yml` & `reproduce_bug_reports.yml` -> `python scripts/regenerate_all_orm.py`.
2. **Pre-Commit Automation (`.pre-commit-config.yaml`)**:
   - Runs `krrood check` (including `ModuleLevelOrmInterfaceImportChecker`), `krrood agents-md` (`agent_rules.py`), `krrood skills` (`agent_skills.py`), and `python scripts/sync_version.py` on every commit.
3. **Pytest Collection-Time ORM Auto-Builder (`test/conftest.py` & `test/orm_interface_build.py`)**:
   - `test/conftest.py` registers `--orm-build` (`auto` / `always` / `never`, or `CRAM_ORM_BUILD`).
   - Seven package test suites (`test/krrood_probabilistic_models_test/test_orm/conftest.py`, `test/cramph_test/conftest.py`, `test/segmind_test/conftest.py`, `test/giskardpy_test/conftest.py`, `test/coraplex_test/conftest.py`, `test/experiments_test/conftest.py`, plus `semantic_digital_twin`) call `regenerate_orm_interfaces(OrmPackage.<PKG>)`, which delegates to `WORKSPACE_ORM_INTERFACES.interfaces_needed_by_package(...)`, `is_outdated`, and `regenerate()`.
4. **Cramployer Host & Container Workflows**:
   - Host: `./scripts/cramployer/cramployer <setup|shell|root-shell|ros-build|orm-build|config|help>` -> `python3 -m scripts.cramployer.launch`.
   - Docker image build (`scripts/cramployer/Dockerfile`): `python -m scripts.cramployer.installation /workspace/cram "$TORCH_MODE" "$CI_PACKAGES" "$WORKSPACE_EXTRAS"`.
5. **Interactive Remote Simulation Workflow**:
   - Host: `.claude/skills/cram-live-session/scripts/live_kernel.py <start|perform|raw|wait|status|interrupt>` -> SSH + `docker exec -d` -> container `start_session.sh` / `perform_cells.py` -> Jupyter kernel executing `robocasa_session.py` and user cells.

### Test-Only & Unreferenced Callables Audit

None of the 5 non-production-referenced callables in `wg01_root` are dead code; each reflects a concrete architectural boundary:

- **`TEST_ONLY` (2 callables — live pytest infrastructure)**:
  - `WorkspaceOrmInterfaces.interfaces_needed_by_package` (`cognitive_robot_abstract_machine/orm_interfaces.py`) and `WorkspaceOrmInterfaces.is_outdated` (`cognitive_robot_abstract_machine/orm_interfaces.py`): Called directly by `test/orm_interface_build.py` (which is executed during pytest collection for every ORM-dependent test suite) as well as covered by unit tests in `test/cognitive_robot_abstract_machine_test/test_orm_interfaces.py`. Because their callers reside under `test/`, static analysis marks them `TEST_ONLY`, but removing either would break automatic ORM building across the test suite.
- **`UNREFERENCED` (3 callables — dynamic / interactive / reflective invocation)**:
  - `robocasa_session.run` (`.claude/skills/cram-live-session/templates/robocasa_session.py`): Defined into the remote IPython kernel's global namespace during `live_kernel.py start` so developers and agents call `run(*actions)` interactively in subsequent cells.
  - `CRAMLiveSessionSkill.path` (`agent_skills.py`): A `@classproperty` read reflectively by `krrood skills` when discovering `Skill` subclasses to emit `.claude/skills/cram-live-session/SKILL.md`.
  - `OrmInterface.remove` (`cognitive_robot_abstract_machine/orm_interfaces.py`): Actively called inside `WorkspaceOrmInterfaces.regenerate` (`for interface in self.interfaces: interface.remove()`), where the static call graph did not resolve the element type of `Sequence[OrmInterface]`.

---

## 4. Key Classes & Abstractions

| Subsystem | Class / Symbol | Module | Role |
| --- | --- | --- | --- |
| **ORM Generation** | `OrmInterface`, `WorkspaceOrmInterfaces`, `OrmPackage`, `WORKSPACE_ORM_INTERFACES` | `cognitive_robot_abstract_machine/orm_interfaces.py` | Package ORM descriptor (AST dependency extraction, mtime freshness check) and workspace-wide topological build orchestrator. |
| **ORM Generation** | `BuildProgress`, `GenerationOutput`, `GeneratorStarted` | `orm_interfaces.py`, `orm_generation.py` | Streaming progress protocol parsing `cram-orm-generator-started` and `ClassDiagramProgress` lines into a `tqdm` bar while buffering logs for `OrmGenerationFailedError`. |
| **ORM Governance** | `ModuleLevelOrmInterfaceImportChecker` | `cognitive_robot_abstract_machine/orm_interface_imports.py` | `CodeRuleChecker` banning load-time imports of `ormatic_interface` outside `generate_orm.py`. |
| **Repo Metadata** | `RepositoryFile`, `RepositoryDirectory`, `ChangeKindLabel` | `repository_files.py`, `pull_request_labels.py` | Single-source `PathEnumeration` and `StrEnum` constants shared by rules, CI scripts, and tests. |
| **Versioning** | `Repository`, `VersionedPackage`, `ManagedFile`, `DependencyDeclaration`, `VersionOperator` | `scripts/sync_version.py` | Workspace version model computing `_version.py`, `[tool.uv] cache-keys`, and `==`/`>=` sibling dependency rewrites across all `pyproject.toml` files. |
| **Cramployer Host** | `DeploymentLauncher`, `DeploymentSettings`, `DeploymentCommand` (`ContainerCommand`, `EnvironmentSetup`, `RootShell`, `ConfigurationDisplay`, `UsageDisplay`) | `scripts/cramployer/launch.py`, `settings.py`, `commands.py` | Dependency-free command-pattern host orchestrator managing Compose invocations, multi-stage image builds, and container shells. |
| **Cramployer Hardware & Sources** | `ContainerFeature` (`NvidiaAccess`, `GraphicalAccess`), `SourceContainer`, `SourceTree`, `SourceFile` | `scripts/cramployer/features.py`, `source_container.py`, `source_tree.py` | Composable NVIDIA/X11 Compose overrides (with private `xauth` cookie rewriting) and temporary base-image source extraction/SHA-256 diffing. |
| **Cramployer Installer** | `Installation`, `Workspace`, `Package`, `WorkspaceFeature`, `InstallationError` | `scripts/cramployer/installation.py`, `workspace.py`, `exceptions.py` | Pre-dependency Docker build validator and `install_dependencies.sh` + `uv sync --inexact` runner. |
| **Live Session** | `RemoteContainer`, `LiveKernel`, `RunOutputFollower`, `RunEndExitStatus` | `.claude/skills/cram-live-session/scripts/live_kernel.py` | Multiplexed SSH remote container proxy, detached command runner, selector-based log streamer, and `/proc` CPU-tick deadlock detector. |
| **Live Session** | `KernelConnection`, `KernelOutputLog`, `KernelMessageType` | `.claude/skills/cram-live-session/scripts/perform_cells.py` | `BlockingKernelClient` wrapper streaming IOPub messages and driving `experiments.live_session` cell execution. |
| **Rules & Skills** | `GeneratedORMInterfacesRules`, `KrroodIsolationRules`, `CramphIsolationRules`, `PullRequestLabelsRules`, `CRAMLiveSessionSkill` | `agent_rules.py`, `agent_skills.py` | Declarative `Section` and `Skill` definitions compiled into `AGENTS.md` and `.claude/skills/cram-live-session/SKILL.md`. |

<!-- BEGIN_MODULE_INDEX -->
## Complete Module Index

This package directory covers **29 Python files** and **168 functions/methods** (163 active, 2 test-only, 3 unreferenced).

| Module | Source | Classes | Callables | Active | Test-Only | Unref | Summary |
|---|---|---:|---:|---:|---:|---:|---|
| [`.claude.skills.cram-live-session.scripts.live_kernel`](modules/claude_skills/skills/cram-live-session/scripts/live_kernel.md) | [`live_kernel.py`](../../../.claude/skills/cram-live-session/scripts/live_kernel.py) | 9 | 24 | 24 | 0 | 0 | Host-side CLI controller that drives a persistent IPython kernel running inside a Docker container on a remote SSH host for int... |
| [`.claude.skills.cram-live-session.scripts.perform_cells`](modules/claude_skills/skills/cram-live-session/scripts/perform_cells.md) | [`perform_cells.py`](../../../.claude/skills/cram-live-session/scripts/perform_cells.py) | 4 | 7 | 7 | 0 | 0 | Container-side Jupyter client runner invoked by `live_kernel.py` inside the CRAM Docker container to execute cell-delimited Pyt... |
| [`.claude.skills.cram-live-session.templates.robocasa_session`](modules/claude_skills/skills/cram-live-session/templates/robocasa_session.md) | [`robocasa_session.py`](../../../.claude/skills/cram-live-session/templates/robocasa_session.py) | 0 | 1 | 0 | 0 | 1 | Default session-initialization template executed in raw mode by `live_kernel.py start` to bootstrap an interactive RoboCasa kit... |
| [`agent_rules`](modules/agent_rules.md) | [`agent_rules.py`](../../../agent_rules.py) | 5 | 0 | 0 | 0 | 0 | Repository-specific agent rule definitions consumed by `krrood agents-md` (and verified by pre-commit and CI) to generate the r... |
| [`agent_skills`](modules/agent_skills.md) | [`agent_skills.py`](../../../agent_skills.py) | 4 | 5 | 4 | 0 | 1 | Repository-specific Claude skill specifications consumed by `krrood skills` (and enforced by pre-commit and CI) to generate `.c... |
| `cognitive_robot_abstract_machine` *(exports/metadata only)* | [`__init__.py`](../../../cognitive_robot_abstract_machine/__init__.py) | 0 | 0 | 0 | 0 | 0 | Package initializer / re-exports. |
| `cognitive_robot_abstract_machine._version` *(exports/metadata only)* | [`_version.py`](../../../cognitive_robot_abstract_machine/_version.py) | 0 | 0 | 0 | 0 | 0 | Generated package version constant. |
| [`cognitive_robot_abstract_machine.exceptions`](modules/cognitive_robot_abstract_machine/exceptions.md) | [`exceptions.py`](../../../cognitive_robot_abstract_machine/exceptions.py) | 6 | 12 | 12 | 0 | 0 | Repository checkout and ORM-generation exception hierarchy, all implemented as dataclasses inheriting from `krrood.exceptions.D... |
| [`cognitive_robot_abstract_machine.orm_generation`](modules/cognitive_robot_abstract_machine/orm_generation.md) | [`orm_generation.py`](../../../cognitive_robot_abstract_machine/orm_generation.py) | 1 | 5 | 5 | 0 | 0 | Single-interpreter batch runner for ORMatic interface generators, launched by `WorkspaceOrmInterfaces` as `python -P -m cogniti... |
| [`cognitive_robot_abstract_machine.orm_interface_imports`](modules/cognitive_robot_abstract_machine/orm_interface_imports.md) | [`orm_interface_imports.py`](../../../cognitive_robot_abstract_machine/orm_interface_imports.py) | 1 | 1 | 1 | 0 | 0 | Custom AST-based `CodeRuleChecker` (`ModuleLevelOrmInterfaceImportChecker`) registered in `agent_rules.py` and executed by `krr... |
| [`cognitive_robot_abstract_machine.orm_interfaces`](modules/cognitive_robot_abstract_machine/orm_interfaces.md) | [`orm_interfaces.py`](../../../cognitive_robot_abstract_machine/orm_interfaces.py) | 6 | 27 | 24 | 2 | 1 | Central registry, dependency graph resolver, freshness detector, and build orchestrator for all seven generated ORMatic interfa... |
| [`cognitive_robot_abstract_machine.pull_request_labels`](modules/cognitive_robot_abstract_machine/pull_request_labels.md) | [`pull_request_labels.py`](../../../cognitive_robot_abstract_machine/pull_request_labels.py) | 1 | 0 | 0 | 0 | 0 | Structured `StrEnum` (`ChangeKindLabel`) defining the canonical GitHub pull-request change-kind labels (`api-break`, `new-featu... |
| [`cognitive_robot_abstract_machine.repository_files`](modules/cognitive_robot_abstract_machine/repository_files.md) | [`repository_files.py`](../../../cognitive_robot_abstract_machine/repository_files.py) | 2 | 0 | 0 | 0 | 0 | `PathEnumeration` definitions (`RepositoryFile` and `RepositoryDirectory`) providing single-source-of-truth repository-relative... |
| [`scripts.cramployer.commands`](modules/scripts/cramployer/commands.md) | [`commands.py`](../../../scripts/cramployer/commands.py) | 9 | 15 | 15 | 0 | 0 | Command-pattern implementations (`DeploymentCommand` hierarchy) executed on the host machine by `DeploymentLauncher` to manage ... |
| [`scripts.cramployer.exceptions`](modules/scripts/cramployer/exceptions.md) | [`exceptions.py`](../../../scripts/cramployer/exceptions.py) | 8 | 15 | 15 | 0 | 0 | Standalone exception hierarchy for Cramployer installation and host-launcher failures. Deliberately subclasses `ValueError` (im... |
| [`scripts.cramployer.features`](modules/scripts/cramployer/features.md) | [`features.py`](../../../scripts/cramployer/features.py) | 3 | 8 | 8 | 0 | 0 | Composable hardware-access features (`ContainerFeature` hierarchy) attached to Cramployer deployments based on `ENABLE_NVIDIA` ... |
| [`scripts.cramployer.installation`](modules/scripts/cramployer/installation.md) | [`installation.py`](../../../scripts/cramployer/installation.py) | 3 | 3 | 3 | 0 | 0 | Container-build CLI entry point (`python -m scripts.cramployer.installation`) copied into `/deployment/scripts/cramployer/` ins... |
| [`scripts.cramployer.launch`](modules/scripts/cramployer/launch.md) | [`launch.py`](../../../scripts/cramployer/launch.py) | 1 | 1 | 1 | 0 | 0 | Host-side entry point (`python3 -m scripts.cramployer.launch <deployment_dir> [command ...]`) invoked by the `./scripts/cramplo... |
| [`scripts.cramployer.launcher_vocabulary`](modules/scripts/cramployer/launcher_vocabulary.md) | [`launcher_vocabulary.py`](../../../scripts/cramployer/launcher_vocabulary.py) | 12 | 0 | 0 | 0 | 0 | Zero-dependency `StrEnum` and `IntEnum` vocabulary centralizing every external environment variable (`EnvironmentVariable`), fe... |
| [`scripts.cramployer.settings`](modules/scripts/cramployer/settings.md) | [`settings.py`](../../../scripts/cramployer/settings.py) | 1 | 3 | 3 | 0 | 0 | Host deployment configuration dataclass (`DeploymentSettings`) parsed from the shell environment exported by `./cramployer` via... |
| [`scripts.cramployer.source_container`](modules/scripts/cramployer/source_container.md) | [`source_container.py`](../../../scripts/cramployer/source_container.py) | 1 | 4 | 4 | 0 | 0 | Context manager (`SourceContainer`) that creates a stopped temporary Docker container from `cramployer-base:local` on `__enter_... |
| [`scripts.cramployer.source_tree`](modules/scripts/cramployer/source_tree.md) | [`source_tree.py`](../../../scripts/cramployer/source_tree.py) | 3 | 1 | 1 | 0 | 0 | Metadata-independent directory content comparator used by `SourceContainer.matches_sources` to detect drift between editable ho... |
| [`scripts.cramployer.vocabulary`](modules/scripts/cramployer/vocabulary.md) | [`vocabulary.py`](../../../scripts/cramployer/vocabulary.py) | 6 | 0 | 0 | 0 | 0 | Shared zero-dependency `StrEnum` constants imported by both the container-build installer (`installation.py`, `workspace.py`) a... |
| [`scripts.cramployer.workspace`](modules/scripts/cramployer/workspace.md) | [`workspace.py`](../../../scripts/cramployer/workspace.py) | 3 | 4 | 4 | 0 | 0 | Zero-dependency TOML metadata parser and validator for optional workspace extras installed during Cramployer image builds. `Wor... |
| [`scripts.import_distribution_modules`](modules/scripts/import_distribution_modules.md) | [`import_distribution_modules.py`](../../../scripts/import_distribution_modules.py) | 0 | 3 | 3 | 0 | 0 | CI verification script (invoked by `.github/workflows/krrood-distributions.yml`) that validates each standalone `krrood` distri... |
| [`scripts.regenerate_all_orm`](modules/scripts/regenerate_all_orm.md) | [`regenerate_all_orm.py`](../../../scripts/regenerate_all_orm.py) | 0 | 1 | 1 | 0 | 0 | User-facing and CI CLI script that rebuilds all seven repository ORMatic interfaces (`ormatic_interface.py`) from scratch in de... |
| [`scripts.run_library_tests`](modules/scripts/run_library_tests.md) | [`run_library_tests.py`](../../../scripts/run_library_tests.py) | 0 | 1 | 1 | 0 | 0 | CI test-execution driver invoked inside `.github/workflows/ci_reusable.yml` to execute a single matrix job's library test suite... |
| [`scripts.select_continuous_integration_jobs`](modules/scripts/select_continuous_integration_jobs.md) | [`select_continuous_integration_jobs.py`](../../../scripts/select_continuous_integration_jobs.py) | 0 | 1 | 1 | 0 | 0 | CI change-impact analyzer and GitHub Actions matrix generator invoked by `.github/workflows/ci.yml`. It locates the git reposit... |
| [`scripts.sync_version`](modules/scripts/sync_version.md) | [`sync_version.py`](../../../scripts/sync_version.py) | 8 | 26 | 26 | 0 | 0 | Workspace-wide release version synchronizer invoked by the `sync-version` pre-commit hook and developer release workflows. It r... |
<!-- END_MODULE_INDEX -->
