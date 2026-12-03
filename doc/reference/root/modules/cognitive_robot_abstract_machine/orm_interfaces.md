[Master Index](../../../README.md) / [Package Guide (`root`)](../../README.md)

# Module `cognitive_robot_abstract_machine.orm_interfaces`

- **Source:** [`cognitive_robot_abstract_machine/orm_interfaces.py`](../../../../../cognitive_robot_abstract_machine/orm_interfaces.py) (605 lines)
- **Package / Subpackage:** `root/cognitive_robot_abstract_machine`
- **Definitions:** 6 classes, 0 top-level functions, 27 total functions/methods (24 active, 2 test-only, 1 unreferenced)

## Overview

Central registry, dependency graph resolver, freshness detector, and build orchestrator for all seven generated ORMatic interfaces in the monorepo (`OrmPackage` and `WORKSPACE_ORM_INTERFACES`: `krrood.probabilistic_models`, `semantic_digital_twin`, `cramph`, `segmind`, `giskardpy`, `coraplex`, and `experiments`). Each `OrmInterface` inspects its `generate_orm.py` AST to discover upstream ORM dependencies and compares `ormatic_interface.py` mtime against its own sources and the `krrood`/`cognitive_robot_abstract_machine` mapping engine; `WorkspaceOrmInterfaces` topologically sorts builds (`interfaces_in_build_order`), computes minimal transitive closures for per-package test suites (`interfaces_needed_by_package`), wipes stale interfaces before regenerating them in a single `orm_generation` subprocess, and drives a `tqdm` `BuildProgress` bar by parsing `GeneratorStarted` and `ClassDiagramProgress` lines via `GenerationOutput`.

> **Module docstring:** The ORM interfaces the packages of this repository generate with ORMatic.

The interfaces are generated rather than written, so the repository ignores them instead
of tracking them: a fresh checkout carries no database mapping at all, and nothing can
be persisted or turned into a data access object until they have been generated once.

## Contents

- **Classes:** [`OrmScriptFileName`](#class-ormscriptfilename) (0 methods), [`BuildProgress`](#class-buildprogress) (6 methods), [`OrmInterface`](#class-orminterface) (10 methods), [`GenerationOutput`](#class-generationoutput) (3 methods), [`WorkspaceOrmInterfaces`](#class-workspaceorminterfaces) (8 methods), [`OrmPackage`](#class-ormpackage) (0 methods)

## Classes

### Class `OrmScriptFileName`

**Source:** [`cognitive_robot_abstract_machine/orm_interfaces.py:L47-L57`](../../../../../cognitive_robot_abstract_machine/orm_interfaces.py#L47-L57) | **Bases:** `StrEnum` | **Class references:** 3 prod, 2 test

The names of the scripts every package with an ORM interface keeps in its
`scripts` folder.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `BuildProgress`

**Source:** [`cognitive_robot_abstract_machine/orm_interfaces.py:L89-L170`](../../../../../cognitive_robot_abstract_machine/orm_interfaces.py#L89-L170) | **Decorators:** `@dataclass` | **Class references:** 3 prod, 4 test

A bar counting the classes of the interface being built, and how many of the
interfaces are done.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `total_interfaces` | `int` | *(required)* | How many interfaces the build covers. |
| `show_generator_output` | `bool` | *(required)* | Whether the generators write to the terminal, which leaves no room for a bar. |
| `completed_interfaces` | `int` | `field(default=0, init=False)` | How many of them are built. |
| `bar` | `tqdm \| None` | `field(default=None, init=False)` | The bar, absent while the generators have the terminal to themselves. |
| `counted_classes` | `bool` | `field(default=False, init=False)` | Whether the interface being built has said how many classes it holds. |

#### `BuildProgress.__enter__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`cognitive_robot_abstract_machine/orm_interfaces.py:L120-L124`](../../../../../cognitive_robot_abstract_machine/orm_interfaces.py#L120-L124) (5 LOC)

```python
def __enter__(self) -> BuildProgress
```

**Explanation:** Context-manager entry hook for `BuildProgress` that initializes the `tqdm(unit="class")` progress bar and sets its initial completed-interface description (`Building ORM interfaces 0/<total>`) whenever `show_generator_output` is `False`. When `show_generator_output` is `True` (e.g., `regenerate_all_orm.py --debug`), it leaves `self.bar` as `None` so raw generator logging owns the terminal without visual corruption.

**Returns:** `BuildProgress`

**Implementation Details:**
- Mutates state: `self.bar`
- Key calls: `tqdm`, `self.show_interfaces_done`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `BuildProgress.__exit__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`cognitive_robot_abstract_machine/orm_interfaces.py:L126-L128`](../../../../../cognitive_robot_abstract_machine/orm_interfaces.py#L126-L128) (3 LOC)

```python
def __exit__(self, *exception: object) -> None
```

**Explanation:** Context-manager exit hook for `BuildProgress` that cleanly closes the underlying `tqdm` progress bar if one was created (`self.bar is not None`), ensuring terminal cursor state is restored even if `OrmGenerationFailedError` is raised mid-build.

**Parameters:**
- `*exception`: `object`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.bar.close`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `BuildProgress.show_interfaces_done`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cognitive_robot_abstract_machine/orm_interfaces.py:L130-L136`](../../../../../cognitive_robot_abstract_machine/orm_interfaces.py#L130-L136) (7 LOC)

```python
def show_interfaces_done(self) -> None
```

**Explanation:** Put how far along the interfaces are beside the bar.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.bar.set_description_str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within root (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `cognitive_robot_abstract_machine/orm_interfaces.py:123 (BuildProgress.__enter__)`, `cognitive_robot_abstract_machine/orm_interfaces.py:160 (BuildProgress.advance)`, `cognitive_robot_abstract_machine/orm_interfaces.py:170 (BuildProgress.finish)`

#### `BuildProgress.start`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cognitive_robot_abstract_machine/orm_interfaces.py:L138-L147`](../../../../../cognitive_robot_abstract_machine/orm_interfaces.py#L138-L147) (10 LOC)

```python
def start(self, package_name: str) -> None
```

**Explanation:** Begin reporting on the interface of a package.

**Parameters:**
- `package_name`: `str` — The package whose interface is being built.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.counted_classes`
- Key calls: `self.bar.set_postfix_str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within root (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cognitive_robot_abstract_machine/orm_interfaces.py:360 (GenerationOutput.start)`

#### `BuildProgress.advance`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cognitive_robot_abstract_machine/orm_interfaces.py:L149-L161`](../../../../../cognitive_robot_abstract_machine/orm_interfaces.py#L149-L161) (13 LOC)

```python
def advance(self, report: ClassDiagramProgress) -> None
```

**Explanation:** Count one class of the interface being built as done.

**Parameters:**
- `report`: `ClassDiagramProgress` — What the generator said about the class it finished.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.counted_classes`
- Key calls: `self.bar.update`, `self.bar.reset`, `self.show_interfaces_done`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within root (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cognitive_robot_abstract_machine/orm_interfaces.py:349 (GenerationOutput.read)`

#### `BuildProgress.finish`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cognitive_robot_abstract_machine/orm_interfaces.py:L163-L170`](../../../../../cognitive_robot_abstract_machine/orm_interfaces.py#L163-L170) (8 LOC)

```python
def finish(self) -> None
```

**Explanation:** Count the interface being built as done.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.completed_interfaces`
- Key calls: `self.show_interfaces_done`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within root (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `cognitive_robot_abstract_machine/orm_interfaces.py:358 (GenerationOutput.start)`, `cognitive_robot_abstract_machine/orm_interfaces.py:368 (GenerationOutput.finish)`

### Class `OrmInterface`

**Source:** [`cognitive_robot_abstract_machine/orm_interfaces.py:L177-L308`](../../../../../cognitive_robot_abstract_machine/orm_interfaces.py#L177-L308) | **Decorators:** `@dataclass` | **Class references:** 10 prod, 6 test

The ORM interface a single package generates.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `package_name` | `str` | *(required)* | Dotted name of the package's module, whose folder below `src` holds its modules. |
| `repository_root` | `Path` | *(required)* | Root of the checkout the package lives in. |
| `member_directory` | `Path \| None` | `None` | Directory of the workspace member shipping the package, relative to `repository_root`; a folder named like the package if none is given. |

#### `OrmInterface.directory`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cognitive_robot_abstract_machine/orm_interfaces.py:L199-L203`](../../../../../cognitive_robot_abstract_machine/orm_interfaces.py#L199-L203) (5 LOC)

```python
@property
def directory(self) -> Path
```

**Explanation:** The directory of the workspace member shipping the package.

**Returns:** `Path` — Returns `self.repository_root / (self.member_directory or self.package_name)`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within root (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 9, tests: 0)
- Intra-package callers: `cognitive_robot_abstract_machine/orm_interfaces.py:237 (OrmInterface.generator)`, `cognitive_robot_abstract_machine/orm_interfaces.py:251 (OrmInterface.sources)`

#### `OrmInterface.dependencies`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cognitive_robot_abstract_machine/orm_interfaces.py:L206-L230`](../../../../../cognitive_robot_abstract_machine/orm_interfaces.py#L206-L230) (25 LOC)

```python
@cached_property
def dependencies(self) -> tuple[str, ...]
```

**Explanation:** Cached property that statically discovers which upstream workspace ORM interfaces this package builds on without executing the generator. It parses `self.generator` (`scripts/generate_orm.py`) with `ast.parse`, extracts module-level `ast.Import` statements via `krrood.source_analysis.import_scope.module_level_imports`, filters for module names ending in `.orm.ormatic_interface`, strips that suffix to recover package names, excludes self-references, and deduplicates while preserving declaration order. Consumed by `WorkspaceOrmInterfaces.interfaces_in_build_order` and `interfaces_needed_by_package`.

**Returns:** `tuple[str, ...]` — The names of the packages whose generated interface this interface's generator imports with a module-level `import` statement, and so builds on.

**Implementation Details:**
- Key calls: `tuple`, `dict.fromkeys`, `module.removesuffix`, `module.endswith`, `Path`, `module_level_imports`, `isinstance`, `ast.parse`, `self.generator.read_text`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 2)
- Polymorphic/dynamic production references: `cognitive_robot_abstract_machine/orm_interfaces.py:400 (WorkspaceOrmInterfaces.interfaces_in_build_order)`, `cognitive_robot_abstract_machine/orm_interfaces.py:429 (WorkspaceOrmInterfaces.interfaces_needed_by_package)`, `scripts/sync_version.py:106 (DependencyDeclaration.declared_specifiers)`
- Test references: `test/cognitive_robot_abstract_machine_test/test_generation_order.py:22 (test_every_interface_follows_the_ones_it_builds_on)`, `test/cognitive_robot_abstract_machine_test/test_orm_interfaces.py:336 (test_an_interface_builds_on_the_interfaces_its_generator_imports)`

#### `OrmInterface.generator`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cognitive_robot_abstract_machine/orm_interfaces.py:L233-L237`](../../../../../cognitive_robot_abstract_machine/orm_interfaces.py#L233-L237) (5 LOC)

```python
@property
def generator(self) -> Path
```

**Explanation:** The script that generates this interface.

**Returns:** `Path` — Returns `self.directory / 'scripts' / OrmScriptFileName.GENERATOR`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within root (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 1, tests: 5)
- Intra-package callers: `cognitive_robot_abstract_machine/orm_interfaces.py:211 (OrmInterface.dependencies)`, `cognitive_robot_abstract_machine/orm_interfaces.py:278 (OrmInterface.inputs)`, `cognitive_robot_abstract_machine/orm_interfaces.py:289 (OrmInterface.is_outdated)`, `cognitive_robot_abstract_machine/orm_interfaces.py:308 (OrmInterface.require_generator)`, `cognitive_robot_abstract_machine/orm_interfaces.py:307 (OrmInterface.require_generator)`
- Test references: `test/cognitive_robot_abstract_machine_test/test_orm_interfaces.py:209 (test_missing_generator_names_its_package)`, `test/cognitive_robot_abstract_machine_test/test_orm_interfaces.py:215 (test_missing_generator_names_its_package)`, `test/cognitive_robot_abstract_machine_test/test_orm_interfaces.py:225 (test_every_workspace_package_has_a_generator)`, `test/cognitive_robot_abstract_machine_test/test_orm_interfaces.py:589 (test_a_changed_generator_outdates_the_interface_it_writes)`, `test/cognitive_robot_abstract_machine_test/test_orm_interfaces.py:603 (test_a_missing_generator_leaves_its_interface_outdated)`

#### `OrmInterface.path`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cognitive_robot_abstract_machine/orm_interfaces.py:L240-L244`](../../../../../cognitive_robot_abstract_machine/orm_interfaces.py#L240-L244) (5 LOC)

```python
@property
def path(self) -> Path
```

**Explanation:** The generated interface file.

**Returns:** `Path` — Returns `self.sources / 'orm' / INTERFACE_FILE_NAME`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within root (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 1, tests: 4)
- Intra-package callers: `cognitive_robot_abstract_machine/orm_interfaces.py:276 (OrmInterface.inputs)`, `cognitive_robot_abstract_machine/orm_interfaces.py:289 (OrmInterface.is_outdated)`, `cognitive_robot_abstract_machine/orm_interfaces.py:291 (OrmInterface.is_outdated)`, `cognitive_robot_abstract_machine/orm_interfaces.py:299 (OrmInterface.remove)`
- Test references: `test/cognitive_robot_abstract_machine_test/test_orm_interfaces.py:155 (test_regeneration_fills_every_interface)`, `test/cognitive_robot_abstract_machine_test/test_orm_interfaces.py:215 (test_missing_generator_names_its_package)`, `test/cognitive_robot_abstract_machine_test/test_orm_interfaces.py:238 (test_this_repository_ignores_every_generated_interface)`, `test/cognitive_robot_abstract_machine_test/test_orm_interfaces.py:526 (change_after_the_build)`

#### `OrmInterface.sources`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cognitive_robot_abstract_machine/orm_interfaces.py:L247-L251`](../../../../../cognitive_robot_abstract_machine/orm_interfaces.py#L247-L251) (5 LOC)

```python
@property
def sources(self) -> Path
```

**Explanation:** The source folder holding the modules this interface maps.

**Returns:** `Path` — Returns `self.directory.joinpath('src', *self.package_name.split('.'))`.

**Implementation Details:**
- Key calls: `self.directory.joinpath`, `self.package_name.split`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within root (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `cognitive_robot_abstract_machine/orm_interfaces.py:244 (OrmInterface.path)`, `cognitive_robot_abstract_machine/orm_interfaces.py:274 (OrmInterface.inputs)`
- Test references: `test/cognitive_robot_abstract_machine_test/test_orm_interfaces.py:550 (test_a_changed_module_outdates_the_interface_of_its_package)`, `test/cognitive_robot_abstract_machine_test/test_orm_interfaces.py:561 (test_a_changed_module_leaves_the_interface_of_another_package_alone)`

#### `OrmInterface.mapping_engine_sources`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cognitive_robot_abstract_machine/orm_interfaces.py:L254-L261`](../../../../../cognitive_robot_abstract_machine/orm_interfaces.py#L254-L261) (8 LOC)

```python
@property
def mapping_engine_sources(self) -> list[Path]
```

**Explanation:** The folders of the library that maps this package's classes and of the module
that runs its generator.

**Returns:** `list[Path]` — Returns `[self.repository_root / folder for folder in MAPPING_ENGINE_SOURCE_FOLDERS]`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within root (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `cognitive_robot_abstract_machine/orm_interfaces.py:274 (OrmInterface.inputs)`
- Test references: `test/cognitive_robot_abstract_machine_test/test_orm_interfaces.py:576 (test_a_changed_mapping_engine_module_outdates_every_interface)`

#### `OrmInterface.inputs`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cognitive_robot_abstract_machine/orm_interfaces.py:L264-L278`](../../../../../cognitive_robot_abstract_machine/orm_interfaces.py#L264-L278) (15 LOC)

```python
@property
def inputs(self) -> list[Path]
```

**Explanation:** Property returning every file that contributes to building this package's ORM interface: `self.generator` (`scripts/generate_orm.py`), every `.py` module under `self.sources` (excluding the generated `self.path` itself so writing the output never self-invalidates), and every `.py` module under `MAPPING_ENGINE_SOURCE_FOLDERS` (`krrood/` and `cognitive_robot_abstract_machine/`). Used by `OrmInterface.is_outdated` for mtime-based incremental rebuild detection.

**Contract (Docstring):** The files this package contributes to a build: its generator, the modules of its
source folder, and those of the mapping engine.

The interface itself is written by a build rather than read by one, so it is not
among them.

**Returns:** `list[Path]`

**Implementation Details:**
- Key calls: `source_folder.rglob`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within root (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cognitive_robot_abstract_machine/orm_interfaces.py:292 (OrmInterface.is_outdated)`

#### `OrmInterface.is_outdated`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cognitive_robot_abstract_machine/orm_interfaces.py:L281-L292`](../../../../../cognitive_robot_abstract_machine/orm_interfaces.py#L281-L292) (12 LOC)

```python
@property
def is_outdated(self) -> bool
```

**Explanation:** Property determining whether this package's generated `ormatic_interface.py` requires regeneration. Returns `True` immediately if either the generated interface file (`self.path`) or its generator script (`self.generator`) is absent—intentionally marking broken checkouts as outdated so a build runs and surfaces `MissingORMGeneratorError` rather than silently skipping. Otherwise it compares `self.path.stat().st_mtime` against every file in `self.inputs` (the generator script, all `.py` files under the package's `src` tree excluding `self.path`, and all `.py` files under `krrood/` and `cognitive_robot_abstract_machine/`), returning `True` if any input is newer.

**Contract (Docstring):** Whether this interface is missing, or older than a file this package contributes
to a build.

> **Note:** A checkout that cannot build the interface counts as outdated, so the
    build runs and reports what it is missing rather than being skipped.

**Returns:** `bool`

**Implementation Details:**
- Key calls: `any`, `source.stat`, `self.path.stat`, `self.path.exists`, `self.generator.exists`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 6)
- Polymorphic/dynamic production references: `cognitive_robot_abstract_machine/orm_interfaces.py:448 (WorkspaceOrmInterfaces.is_outdated)`
- Test references: `test/cognitive_robot_abstract_machine_test/test_orm_interfaces.py:540 (test_a_missing_interface_is_outdated)`, `test/cognitive_robot_abstract_machine_test/test_orm_interfaces.py:552 (test_a_changed_module_outdates_the_interface_of_its_package)`, `test/cognitive_robot_abstract_machine_test/test_orm_interfaces.py:563 (test_a_changed_module_leaves_the_interface_of_another_package_alone)`, `test/cognitive_robot_abstract_machine_test/test_orm_interfaces.py:579 (test_a_changed_mapping_engine_module_outdates_every_interface)`, `test/cognitive_robot_abstract_machine_test/test_orm_interfaces.py:591 (test_a_changed_generator_outdates_the_interface_it_writes)` (+1 more)

#### `OrmInterface.remove`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`cognitive_robot_abstract_machine/orm_interfaces.py:L294-L299`](../../../../../cognitive_robot_abstract_machine/orm_interfaces.py#L294-L299) (6 LOC)

```python
def remove(self) -> None
```

**Explanation:** Deletes this package's generated `ormatic_interface.py` file (`self.path.unlink(missing_ok=True)`) prior to regeneration. Invoked across all target interfaces at the start of `WorkspaceOrmInterfaces.regenerate` so no generator can accidentally import a stale interface from a prior build while new interfaces are being generated.

**Contract (Docstring):** Delete the interface, so that a stale version cannot be imported while the new
one is generated.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.path.unlink`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `OrmInterface.require_generator`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cognitive_robot_abstract_machine/orm_interfaces.py:L301-L308`](../../../../../cognitive_robot_abstract_machine/orm_interfaces.py#L301-L308) (8 LOC)

```python
def require_generator(self) -> None
```

**Explanation:** Pre-flight validation guard called by `WorkspaceOrmInterfaces.regenerate` for every target interface before spawning the generation subprocess. Checks `self.generator.exists()` and raises `MissingORMGeneratorError(self.package_name, self.generator)` immediately if a package's `scripts/generate_orm.py` is missing, preventing partial builds on incomplete checkouts.

**Contract (Docstring):** Make sure the package still has the script that generates its interface.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.generator.exists`, `MissingORMGeneratorError`
- Raises: `MissingORMGeneratorError`; `MissingOrmGeneratorError` (If the package has no generator.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `cognitive_robot_abstract_machine/orm_interfaces.py:464 (WorkspaceOrmInterfaces.regenerate)`

### Class `GenerationOutput`

**Source:** [`cognitive_robot_abstract_machine/orm_interfaces.py:L315-L368`](../../../../../cognitive_robot_abstract_machine/orm_interfaces.py#L315-L368) | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

What a generation run writes, read back one line at a time.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `progress` | `BuildProgress` | *(required)* | What the classes and interfaces the run finishes are reported to. |
| `package_name` | `str \| None` | `field(default=None, init=False)` | The package whose generator is running, absent until the run names one. |
| `written` | `list[str]` | `field(default_factory=list, init=False)` | The lines carrying no report, kept for a failure to quote. |

#### `GenerationOutput.read`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cognitive_robot_abstract_machine/orm_interfaces.py:L335-L349`](../../../../../cognitive_robot_abstract_machine/orm_interfaces.py#L335-L349) (15 LOC)

```python
def read(self, line: str) -> None
```

**Explanation:** Line-by-line parser fed by `WorkspaceOrmInterfaces.run_reporting_to` from the merged stdout/stderr stream of the `orm_generation` subprocess. Recognizes `GeneratorStarted` markers to switch packages (`self.start`), recognizes `ClassDiagramProgress` lines to advance the `tqdm` class counter (`self.progress.advance`), and buffers every other line in `self.written` so complete diagnostic logs are attached to `OrmGenerationFailedError` if generation fails.

**Contract (Docstring):** Take in one line of the run's output.

**Parameters:**
- `line`: `str` — The line, as the run wrote it.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.progress.advance`, `self.written.append`, `ClassDiagramProgress.from_line`, `self.start`, `orm_generation.GeneratorStarted.from_line`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within root (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cognitive_robot_abstract_machine/orm_interfaces.py:523 (WorkspaceOrmInterfaces.run_reporting_to)`

#### `GenerationOutput.start`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cognitive_robot_abstract_machine/orm_interfaces.py:L351-L360`](../../../../../cognitive_robot_abstract_machine/orm_interfaces.py#L351-L360) (10 LOC)

```python
def start(self, package_name: str) -> None
```

**Explanation:** Begin reading the output of a package's generator.

**Parameters:**
- `package_name`: `str` — The package the run has moved on to.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.package_name`
- Key calls: `self.progress.start`, `self.progress.finish`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within root (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cognitive_robot_abstract_machine/orm_interfaces.py:343 (GenerationOutput.read)`

#### `GenerationOutput.finish`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cognitive_robot_abstract_machine/orm_interfaces.py:L362-L368`](../../../../../cognitive_robot_abstract_machine/orm_interfaces.py#L362-L368) (7 LOC)

```python
def finish(self) -> None
```

**Explanation:** Count the interface being generated as done.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.progress.finish`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within root (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cognitive_robot_abstract_machine/orm_interfaces.py:528 (WorkspaceOrmInterfaces.run_reporting_to)`

### Class `WorkspaceOrmInterfaces`

**Source:** [`cognitive_robot_abstract_machine/orm_interfaces.py:L375-L541`](../../../../../cognitive_robot_abstract_machine/orm_interfaces.py#L375-L541) | **Decorators:** `@dataclass` | **Class references:** 1 prod, 47 test

The ORM interfaces of a checkout, as one unit.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `interfaces` | `Sequence[OrmInterface]` | *(required)* | The interfaces, in any order. |

#### `WorkspaceOrmInterfaces.interfaces_in_build_order`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cognitive_robot_abstract_machine/orm_interfaces.py:L386-L411`](../../../../../cognitive_robot_abstract_machine/orm_interfaces.py#L386-L411) (26 LOC)

```python
@cached_property
def interfaces_in_build_order(self) -> tuple[OrmInterface, ...]
```

**Explanation:** Cached property that computes a deterministic topological ordering of `self.interfaces` so every package's ORM interface is built strictly after every upstream interface listed in its `dependencies`. Iteratively selects the first remaining interface in declaration order whose dependency set is a subset of `placed_package_names`, preserving declaration order among independent branches; if a pass finds no buildable interface while `remaining` is non-empty, it raises `UnorderableOrmInterfacesError` naming the cyclic or externally dependent packages.

**Returns:** `tuple[OrmInterface, ...]` — The interfaces, each after every interface it builds on, and otherwise in the order of `interfaces`.

**Implementation Details:**
- Key calls: `tuple`, `next`, `set`, `UnorderableOrmInterfacesError`, `ordered.append`, `placed_package_names.add`, `remaining.remove`, `list`
- Raises: `UnorderableOrmInterfacesError` (If no such order exists.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within root (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 3)
- Intra-package callers: `cognitive_robot_abstract_machine/orm_interfaces.py:485 (WorkspaceOrmInterfaces.command)`, `cognitive_robot_abstract_machine/orm_interfaces.py:538 (WorkspaceOrmInterfaces.unbuilt_package_name)`, `cognitive_robot_abstract_machine/orm_interfaces.py:541 (WorkspaceOrmInterfaces.unbuilt_package_name)`
- Test references: `test/cognitive_robot_abstract_machine_test/test_generation_order.py:21 (test_every_interface_follows_the_ones_it_builds_on)`, `test/cognitive_robot_abstract_machine_test/test_orm_interfaces.py:325 (test_interfaces_building_on_an_interface_outside_the_workspace_cannot_be_ordered)`, `test/cognitive_robot_abstract_machine_test/test_orm_interfaces.py:353 (package_names_of_workspace)`

#### `WorkspaceOrmInterfaces.interfaces_needed_by_package`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`cognitive_robot_abstract_machine/orm_interfaces.py:L413-L436`](../../../../../cognitive_robot_abstract_machine/orm_interfaces.py#L413-L436) (24 LOC)

```python
def interfaces_needed_by_package(self, package_name: str) -> WorkspaceOrmInterfaces
```

**Explanation:** Computes the minimal transitive closure of ORM interfaces required by `package_name` by performing a depth-first traversal over `OrmInterface.dependencies`, raising `UnknownOrmPackageError` if `package_name` is not registered, and returning a new `WorkspaceOrmInterfaces` subset preserving original ordering. Actively called by `test/orm_interface_build.py` (imported from per-package `test/*/conftest.py` hooks) so package test suites only regenerate their own ORM interface and its upstream dependencies.

**Parameters:**
- `package_name`: `str` — The package whose ORM model is read.

**Returns:** `WorkspaceOrmInterfaces` — The package's interface and every interface it builds on.

**Implementation Details:**
- Key calls: `WorkspaceOrmInterfaces`, `tuple`, `unvisited_package_names.pop`, `needed_package_names.add`, `unvisited_package_names.extend`, `set`, `UnknownOrmPackageError`
- Raises: `UnknownOrmPackageError` (If no interface belongs to the package.)

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (5 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 5)
- Test references: `test/cognitive_robot_abstract_machine_test/test_orm_interfaces.py:362 (test_a_package_needs_its_interface_and_every_one_it_builds_on)`, `test/cognitive_robot_abstract_machine_test/test_orm_interfaces.py:377 (test_a_package_does_not_need_the_interfaces_of_another_branch)`, `test/cognitive_robot_abstract_machine_test/test_orm_interfaces.py:391 (test_a_package_building_on_nothing_needs_only_its_own_interface)`, `test/cognitive_robot_abstract_machine_test/test_orm_interfaces.py:404 (test_a_package_without_an_interface_is_rejected)`, `test/orm_interface_build.py:172 (regenerate_orm_interfaces)`

#### `WorkspaceOrmInterfaces.is_outdated`

- **Kind:** `property` | **Usage:** 🟡 Test-Only | **Source:** [`cognitive_robot_abstract_machine/orm_interfaces.py:L439-L448`](../../../../../cognitive_robot_abstract_machine/orm_interfaces.py#L439-L448) (10 LOC)

```python
@property
def is_outdated(self) -> bool
```

**Explanation:** Property returning `True` if any `OrmInterface` in `self.interfaces` reports `is_outdated`. Actively invoked by `OrmBuild.builds` in `test/orm_interface_build.py` under default `--orm-build=auto` mode so pytest runs skip the ~1-minute ORM regeneration whenever all needed interfaces are already newer than their sources and mapping engine.

**Contract (Docstring):** Whether any interface is missing, or older than a file of the checkout a build
reads.

> **Note:** A build covers every interface at once, so a package whose ORM model
    another builds on outdates the whole workspace through its own interface,
    and no interface has to look past its own package.

**Returns:** `bool`

**Implementation Details:**
- Key calls: `any`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (10 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 10)
- Test references: `test/cognitive_robot_abstract_machine_test/test_orm_interfaces.py:533 (test_a_freshly_built_checkout_is_current)`, `test/cognitive_robot_abstract_machine_test/test_orm_interfaces.py:540 (test_a_missing_interface_is_outdated)`, `test/cognitive_robot_abstract_machine_test/test_orm_interfaces.py:541 (test_a_missing_interface_is_outdated)`, `test/cognitive_robot_abstract_machine_test/test_orm_interfaces.py:552 (test_a_changed_module_outdates_the_interface_of_its_package)`, `test/cognitive_robot_abstract_machine_test/test_orm_interfaces.py:563 (test_a_changed_module_leaves_the_interface_of_another_package_alone)` (+5 more)

#### `WorkspaceOrmInterfaces.regenerate`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cognitive_robot_abstract_machine/orm_interfaces.py:L450-L470`](../../../../../cognitive_robot_abstract_machine/orm_interfaces.py#L450-L470) (21 LOC)

```python
def regenerate(self, show_generator_output: bool=False) -> None
```

**Explanation:** Top-level orchestrator that rebuilds every interface in this `WorkspaceOrmInterfaces` collection cleanly from scratch in topological dependency order. First deletes all existing `ormatic_interface.py` files (`interface.remove()`) so no generator can accidentally import a stale interface, validates that every generator exists (`interface.require_generator()`), opens a `BuildProgress` context manager, and executes the single-interpreter `orm_generation` subprocess either directly attached to the terminal (`show_generator_output=True`) or piped into `run_reporting_to(progress)`. Called by `scripts/regenerate_all_orm.py` and the pytest collection hook `test/orm_interface_build.py`.

**Contract (Docstring):** Build every interface anew, from an empty state and in dependency order.

> **Note:** This takes about a minute, since every package's generator introspects
    its whole class hierarchy.

**Parameters:**
- `show_generator_output`: `bool` = `False` — Whether to let the generators write to the terminal. Their logging and the progress bar cannot share it, so asking for one leaves out the other.

**Returns:** `None`

**Implementation Details:**
- Key calls: `BuildProgress`, `len`, `self.run_writing_to_the_terminal`, `self.run_reporting_to`, `interface.require_generator`, `interface.remove`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 21)
- Polymorphic/dynamic production references: `scripts/regenerate_all_orm.py:29 (main)`
- Test references: `test/cognitive_robot_abstract_machine_test/test_orm_interface_build_hook.py:129 (current_interfaces)`, `test/cognitive_robot_abstract_machine_test/test_orm_interfaces.py:135 (test_regeneration_runs_the_generators_in_dependency_order)`, `test/cognitive_robot_abstract_machine_test/test_orm_interfaces.py:144 (test_regeneration_clears_every_interface_before_generating_any)`, `test/cognitive_robot_abstract_machine_test/test_orm_interfaces.py:152 (test_regeneration_fills_every_interface)`, `test/cognitive_robot_abstract_machine_test/test_orm_interfaces.py:170 (test_the_generators_share_one_interpreter)` (+16 more)

#### `WorkspaceOrmInterfaces.command`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cognitive_robot_abstract_machine/orm_interfaces.py:L473-L486`](../../../../../cognitive_robot_abstract_machine/orm_interfaces.py#L473-L486) (14 LOC)

```python
@property
def command(self) -> list[str]
```

**Explanation:** Property that constructs the exact subprocess command `[sys.executable, "-P", "-m", "cognitive_robot_abstract_machine.orm_generation", *generator_paths]` ordered by `self.interfaces_in_build_order`. Passes Python's `-P` safe-path flag so the current working directory is kept off `sys.path` and local source folders cannot shadow installed packages during ORM introspection.

**Contract (Docstring):** The command that runs every generator in one interpreter.

> **Note:** `-P` keeps the working directory off `sys.path`, where the
    source folder of a package would shadow the installed one.

**Returns:** `list[str]`

**Implementation Details:**
- Key calls: `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within root (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `cognitive_robot_abstract_machine/orm_interfaces.py:496 (WorkspaceOrmInterfaces.run_writing_to_the_terminal)`, `cognitive_robot_abstract_machine/orm_interfaces.py:512 (WorkspaceOrmInterfaces.run_reporting_to)`

#### `WorkspaceOrmInterfaces.run_writing_to_the_terminal`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cognitive_robot_abstract_machine/orm_interfaces.py:L488-L497`](../../../../../cognitive_robot_abstract_machine/orm_interfaces.py#L488-L497) (10 LOC)

```python
def run_writing_to_the_terminal(self) -> None
```

**Explanation:** Run the generators with the terminal, so their logging can be read as it
happens.

**Returns:** `None`

**Implementation Details:**
- Key calls: `subprocess.run`, `OrmGenerationFailedError`
- Raises: `OrmGenerationFailedError` (If a generator exits without having built its interface.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within root (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cognitive_robot_abstract_machine/orm_interfaces.py:468 (WorkspaceOrmInterfaces.regenerate)`

#### `WorkspaceOrmInterfaces.run_reporting_to`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cognitive_robot_abstract_machine/orm_interfaces.py:L499-L528`](../../../../../cognitive_robot_abstract_machine/orm_interfaces.py#L499-L528) (30 LOC)

```python
def run_reporting_to(self, progress: BuildProgress) -> None
```

**Explanation:** Spawns the `orm_generation` subprocess (`self.command`) with `stderr` merged into `stdout` and `ProgressEnvironmentVariable.REPORT_PROGRESS="1"` injected into the child environment so `krrood` and `orm_generation` emit structured progress lines. Streams every line through `GenerationOutput.read`, which updates the `BuildProgress` bar for `GeneratorStarted` and `ClassDiagramProgress` lines while buffering non-progress log lines in `output.written`. After process exit, raises `OrmGenerationFailedError(self.unbuilt_package_name, "".join(output.written))` on non-zero return codes so failure diagnostics show all captured generator output, or calls `output.finish()` on success.

**Contract (Docstring):** Run the generators, counting the classes they report and keeping the rest of
what they write for a failure to report.

A generator logs its way through a whole class hierarchy, which would bury the
bar, so its logging is held back rather than shown.

**Parameters:**
- `progress`: `BuildProgress` — What to report the classes and interfaces they finish to.

**Returns:** `None`

**Implementation Details:**
- Key calls: `output.finish`, `generation.wait`, `OrmGenerationFailedError`, `''.join`, `output.read`, `GenerationOutput`, `subprocess.Popen`
- Raises: `OrmGenerationFailedError` (If a generator exits without having built its interface.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within root (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `cognitive_robot_abstract_machine/orm_interfaces.py:470 (WorkspaceOrmInterfaces.regenerate)`
- Test references: `test/cognitive_robot_abstract_machine_test/test_orm_interfaces.py:491 (test_the_bar_learns_how_many_classes_an_interface_holds)`, `test/cognitive_robot_abstract_machine_test/test_orm_interfaces.py:502 (test_the_interfaces_done_are_counted_as_the_build_goes)`

#### `WorkspaceOrmInterfaces.unbuilt_package_name`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cognitive_robot_abstract_machine/orm_interfaces.py:L531-L541`](../../../../../cognitive_robot_abstract_machine/orm_interfaces.py#L531-L541) (11 LOC)

```python
@property
def unbuilt_package_name(self) -> str
```

**Explanation:** The package whose interface a failed build left unwritten.

A generator writes its interface last, so the first one missing is the one that
gave up.

**Returns:** `str`

**Implementation Details:**
- Key calls: `interface.path.exists`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within root (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `cognitive_robot_abstract_machine/orm_interfaces.py:497 (WorkspaceOrmInterfaces.run_writing_to_the_terminal)`, `cognitive_robot_abstract_machine/orm_interfaces.py:526 (WorkspaceOrmInterfaces.run_reporting_to)`

### Class `OrmPackage`

**Source:** [`cognitive_robot_abstract_machine/orm_interfaces.py:L547-L585`](../../../../../cognitive_robot_abstract_machine/orm_interfaces.py#L547-L585) | **Bases:** `StrEnum` | **Class references:** 7 prod, 26 test

The packages of this repository that generate an ORM interface.

*No methods defined directly on this class (pure data/enum/marker class).*
