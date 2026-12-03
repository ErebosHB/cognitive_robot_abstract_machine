[Master Index](../../README.md) / [KRROOD](../README.md)

# `krrood` (Root Meta-Package) — Distribution Aggregator, Test Harness & PyCharm Role Plugin

## 1. Overview & Role in CRAM

The root `krrood` distribution (`krrood/pyproject.toml`) is a **pure meta-package** (`[tool.setuptools] packages = []`) that ships no Python runtime modules of its own. Instead, it aggregates **all 14 modular `krrood-*` distributions** pinned at lockstep version `26.11.0` (`krrood-core`, `krrood-serialization`, `krrood-code-generation`, `krrood-symbolic-math`, `krrood-rustworkx-utils`, `krrood-eql`, `krrood-planning`, `krrood-ormatic`, `krrood-probabilistic`, `krrood-rdr`, `krrood-ontomatic`, `krrood-development-tools`, `krrood-random-events`, and `krrood-probabilistic-models`) together with legacy optional/visualization extras (`[dev]`, `[visualization]`) and shared pytest/coverage configuration.

Alongside `pyproject.toml`, the `krrood/` directory houses two small Python files tracked in the workspace index:
1. **`krrood/conftest.py`** — Root pytest hook configuration applied whenever test runs are rooted inside `krrood/`.
2. **`krrood/plugins/pycharm/pyroles-pycharm/sample/roles_demo.py`** — Interactive demonstration script bundled with the Kotlin/Gradle **Python Role Lens (`pyroles-pycharm`)** PyCharm plugin, which gives IDE completion, inferred type hover, and go-to-declaration across `krrood`'s `Role[T]` `__getattr__` delegation pattern.

## 2. Architecture & Subsystems

The root `krrood` subpackage contains **2 Python files** (**117 LOC**, **6 classes**, **4 callables**) plus packaging and IDE plugin metadata:

1. **Meta-Package Dependency Aggregation (`krrood/pyproject.toml`)**:
   - Declares exact `==26.11.0` pins for all 14 `krrood-*` workspace members (kept synchronized by `scripts/sync_version.py`), plus legacy third-party dependencies (`black`, `owlrl`, `pygraphviz`, `pyparsing`, `ucimlrepo`, `pdbpp`, `pydot`, `graphviz`) preserved from before the package split.
   - Exposes `[project.optional-dependencies]` for `dev` (`pytest`, `mypy`, `matplotlib`, `igraph`, `pyyaml`) and `visualization` (`krrood-rustworkx-utils[visualization]==26.11.0`).
   - Configures pytest discovery (`testpaths = ["test"]`, `--strict-markers`) and coverage exclusions (`__repr__`, `if TYPE_CHECKING:`, `Protocol`, `@abstractmethod`).
2. **Doctest Live-Logging Guard (`krrood/conftest.py`)**:
   - Installs a `@pytest.hookimpl(hookwrapper=True, trylast=True)` `pytest_runtest_call` hook that checks `isinstance(item, DoctestItem)`. For doctests, it temporarily raises `logging-plugin`'s `log_cli_handler` level to `logging.CRITICAL + 1` before yielding and restores the original level afterward, preventing live CLI logs from interleaving with pytest's stdout capture while keeping log records visible in captured logs.
3. **PyCharm Role Lens Plugin & Demo (`krrood/plugins/pycharm/pyroles-pycharm/`)**:
   - A standalone Gradle/IntelliJ Platform plugin project (`build.gradle.kts`) providing static IDE support for `Role[T]` delegation.
   - `sample/roles_demo.py` defines a self-contained structural `Role[RoleTakerT]` dataclass (delegating via `__getattr__`) and exercises three delegation topologies in `demo()`:
     - **Direct role**: `Teacher(Role[Person])` accessing `Person.name`, `Person.age`, and inherited `Entity.id` / `Entity.describe()`.
     - **Transitive role inheritance**: `SeniorTeacher(Teacher)` resolving delegated attributes through its superclass `Teacher`.
     - **Nested role composition**: `Department(Role[Teacher])` accessing both `Teacher.courses` and transitively delegated `Person.name`.

```mermaid
flowchart TB
    META["krrood Meta-Package (krrood/pyproject.toml, packages = [])"]

    subgraph Dists["14 Aggregated krrood-* Distributions (==26.11.0)"]
        FOUND["Foundation (krrood-core, krrood-serialization, krrood-code-generation, krrood-rustworkx-utils, krrood-development-tools)"]
        SYM["Symbolic & Query (krrood-symbolic-math, krrood-eql, krrood-ormatic, krrood-ontomatic, krrood-rdr, krrood-planning)"]
        PROB["Probabilistic (krrood-random-events, krrood-probabilistic-models, krrood-probabilistic)"]
    end

    subgraph Tooling["Root Directory Files"]
        CONF["krrood/conftest.py (pytest_runtest_call doctest log_cli_handler guard)"]
        PLUG["plugins/pycharm/pyroles-pycharm (Gradle PyCharm Role Lens plugin)"]
        DEMO["sample/roles_demo.py (Role, Entity, Person, Teacher, SeniorTeacher, Department, demo)"]
        PLUG --> DEMO
    end

    META --> FOUND
    META --> SYM
    META --> PROB
```

## 3. What Is Currently Used (Active Execution Paths & Workflows)

### Usage Breakdown (`manifest.json` & `repo_index.json`)

Across **4 callables** in 2 files (**3 active**, **0 test-only**, **1 unreferenced**):
- **1** `ACTIVE_ENTRY_POINT`: `roles_demo.demo` (executed via `if __name__ == "__main__": demo()` when developers run the PyCharm plugin sandbox demo).
- **1** `ACTIVE_INTRA_PACKAGE`: `roles_demo.Entity.describe` (called by `roles_demo.demo` to exercise inherited method resolution through role delegation).
- **1** `ACTIVE_FRAMEWORK_HOOK`: `roles_demo.Role.__getattr__` (Python attribute-delegation dunder invoked implicitly on `teacher.name`, `dept.name`, etc.).
- **1** `UNREFERENCED`: `krrood.conftest.pytest_runtest_call` — flagged as unreferenced by static call-site scanning because **pytest discovers and invokes `conftest.py` hook implementations dynamically via `pluggy`**, not via direct Python function calls.

### Active Workflows

1. **Full-Stack `krrood` Installation**: Higher-level workspace packages and developer environments install `krrood` (or individual `krrood-*` distributions) via `uv` workspace resolution, pulling all 14 version-locked distributions through `krrood/pyproject.toml`.
2. **Doctest Execution Under Live Logging**: Running `pytest --doctest-modules` from `krrood/` triggers `krrood/conftest.py`'s `pytest_runtest_call` hook automatically so doctests in `krrood-core` (e.g., `Role`, `SpecificityRankedAlternative`, `SubClassSafeGeneric`) pass even when `log_cli` is enabled.
3. **IDE Role-Lens Plugin Development**: Contributors working on `pyroles-pycharm` launch `./gradlew runIde` and open `sample/roles_demo.py` to interactively verify code completion, type inference, and navigation for `Role[T]` subclasses.

## 4. Key Classes & Abstractions

| Symbol | Module | Purpose & Key Details |
|---|---|---|
| `pytest_runtest_call` | `krrood/conftest.py` | `trylast` pytest hookwrapper that mutes `log_cli_handler` during `DoctestItem` execution and restores its level afterward. |
| `Role[RoleTakerT]` | `roles_demo.py` | Minimal structural `Role` demo dataclass implementing `__getattr__` delegation for testing the `pyroles-pycharm` IDE plugin. |
| `Entity` / `Person` / `Teacher` / `SeniorTeacher` / `Department` | `roles_demo.py` | Sample hierarchy exercising direct, inherited, transitive, and nested role delegation inside `demo()`. |
| `demo()` | `roles_demo.py` | Standalone `__main__` entry point printing delegated attributes and methods across all three role topologies. |

<!-- BEGIN_MODULE_INDEX -->
## Complete Module Index

This package directory covers **2 Python files** and **4 functions/methods** (3 active, 0 test-only, 1 unreferenced).

| Module | Source | Classes | Callables | Active | Test-Only | Unref | Summary |
|---|---|---:|---:|---:|---:|---:|---|
| [`krrood.conftest`](modules/krrood/conftest.md) | [`conftest.py`](../../../../krrood/conftest.py) | 0 | 1 | 0 | 0 | 1 | Root pytest configuration module for test runs executed within the `krrood` meta-package directory. It installs a `pytest_runte... |
| [`krrood.plugins.pycharm.pyroles-pycharm.sample.roles_demo`](modules/pycharm/pyroles-pycharm/sample/roles_demo.md) | [`roles_demo.py`](../../../../krrood/plugins/pycharm/pyroles-pycharm/sample/roles_demo.py) | 6 | 3 | 3 | 0 | 0 | Standalone demonstration script for the `pyroles-pycharm` PyCharm plugin (Python Role Lens), illustrating direct roles (`Teache... |
<!-- END_MODULE_INDEX -->
