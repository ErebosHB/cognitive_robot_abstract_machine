[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-core`)](../../../README.md)

# Module `krrood.source_analysis.import_graph`

- **Source:** [`krrood/krrood-core/src/krrood/source_analysis/import_graph.py`](../../../../../../../krrood/krrood-core/src/krrood/source_analysis/import_graph.py) (205 lines)
- **Package / Subpackage:** `krrood/krrood-core`
- **Definitions:** 4 classes, 0 top-level functions, 10 total functions/methods (10 active, 0 test-only, 0 unreferenced)

## Overview

Implements static import-dependency graph analysis over Python source trees: `PythonSourceFile`, `ModuleLevelImportFinder` (an `ast.NodeVisitor` capturing top-level imports while skipping function bodies and `if TYPE_CHECKING:` blocks), `ModuleImport`, and `ModuleGraph`. `ModuleGraph` scans package directories, resolves absolute and relative imports including parent packages and submodule imports, and backs `krrood-development-tools`' `CoreBoundaryChecker` and CI affected-test selection.

> **Module docstring:** The modules a Python module loads when it is loaded, read from its source.

## Contents

- **Classes:** [`PythonSourceFile`](#class-pythonsourcefile) (0 methods), [`ModuleLevelImportFinder`](#class-modulelevelimportfinder) (5 methods), [`ModuleImport`](#class-moduleimport) (0 methods), [`ModuleGraph`](#class-modulegraph) (5 methods)

## Classes

### Class `PythonSourceFile`

**Source:** [`krrood/krrood-core/src/krrood/source_analysis/import_graph.py:L19-L32`](../../../../../../../krrood/krrood-core/src/krrood/source_analysis/import_graph.py#L19-L32) | **Bases:** `StrEnum` | **Class references:** 5 prod, 0 test

The names that mark the files of Python modules and packages.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ModuleLevelImportFinder`

**Source:** [`krrood/krrood-core/src/krrood/source_analysis/import_graph.py:L39-L84`](../../../../../../../krrood/krrood-core/src/krrood/source_analysis/import_graph.py#L39-L84) | **Bases:** `ast.NodeVisitor` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

Collects the imports a module runs when it is loaded: those outside every function
and outside every `if TYPE_CHECKING:` block.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `imports` | `list[ast.Import \| ast.ImportFrom]` | `field(default_factory=list)` | The imports found so far. |

#### `ModuleLevelImportFinder.type_checking_flag`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/source_analysis/import_graph.py:L51-L55`](../../../../../../../krrood/krrood-core/src/krrood/source_analysis/import_graph.py#L51-L55) (5 LOC)

```python
@classproperty
def type_checking_flag(cls) -> str
```

**Explanation:** The name of the constant that is true only while a type checker reads the code.

**Returns:** `str` — Returns `'TYPE_CHECKING'`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/source_analysis/import_graph.py:68 (ModuleLevelImportFinder.visit_If)`

#### `ModuleLevelImportFinder.visit_FunctionDef`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/source_analysis/import_graph.py:L57-L60`](../../../../../../../krrood/krrood-core/src/krrood/source_analysis/import_graph.py#L57-L60) (4 LOC)

```python
def visit_FunctionDef(self, node: ast.FunctionDef | ast.AsyncFunctionDef) -> None
```

**Explanation:** Skip the function: its body runs only when it is called.

**Parameters:**
- `node`: `ast.FunctionDef | ast.AsyncFunctionDef`

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `ast.NodeVisitor.visit_FunctionDef`
- Polymorphic/dynamic production references: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:978 (RDRWithCodeWriter.read_rule_tree_from_python)`

#### `ModuleLevelImportFinder.visit_If`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-core/src/krrood/source_analysis/import_graph.py:L64-L72`](../../../../../../../krrood/krrood-core/src/krrood/source_analysis/import_graph.py#L64-L72) (9 LOC)

```python
def visit_If(self, node: ast.If) -> None
```

**Explanation:** Skip the body of an `if TYPE_CHECKING:` block, which never runs.

**Parameters:**
- `node`: `ast.If`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.visit`, `ast.unparse(node.test).rpartition`, `ast.unparse`, `self.generic_visit`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (ast.NodeVisitor.visit_If) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `ast.NodeVisitor.visit_If`

#### `ModuleLevelImportFinder.visit_Import`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-core/src/krrood/source_analysis/import_graph.py:L74-L78`](../../../../../../../krrood/krrood-core/src/krrood/source_analysis/import_graph.py#L74-L78) (5 LOC)

```python
def visit_Import(self, node: ast.Import) -> None
```

**Explanation:** Collect the import.

**Parameters:**
- `node`: `ast.Import`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.imports.append`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (ast.NodeVisitor.visit_Import) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `ast.NodeVisitor.visit_Import`

#### `ModuleLevelImportFinder.visit_ImportFrom`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-core/src/krrood/source_analysis/import_graph.py:L80-L84`](../../../../../../../krrood/krrood-core/src/krrood/source_analysis/import_graph.py#L80-L84) (5 LOC)

```python
def visit_ImportFrom(self, node: ast.ImportFrom) -> None
```

**Explanation:** Collect the import.

**Parameters:**
- `node`: `ast.ImportFrom`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.imports.append`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (ast.NodeVisitor.visit_ImportFrom) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `ast.NodeVisitor.visit_ImportFrom`

### Class `ModuleImport`

**Source:** [`krrood/krrood-core/src/krrood/source_analysis/import_graph.py:L88-L102`](../../../../../../../krrood/krrood-core/src/krrood/source_analysis/import_graph.py#L88-L102) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 2 prod, 0 test

One module that an import statement loads, together with the statement.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `statement` | `ast.Import \| ast.ImportFrom` | *(required)* | The import statement. |
| `module` | `str` | *(required)* | The absolute dotted name of a module the statement loads; a module outside the distribution is named by its top-level package. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ModuleGraph`

**Source:** [`krrood/krrood-core/src/krrood/source_analysis/import_graph.py:L109-L205`](../../../../../../../krrood/krrood-core/src/krrood/source_analysis/import_graph.py#L109-L205) | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 6 prod, 2 test

The modules of a distribution and the modules each one loads when it is loaded.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `paths` | `dict[str, Path]` | *(required)* | The file of each module of the distribution, keyed by its dotted name. |

#### `ModuleGraph.from_packages`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/source_analysis/import_graph.py:L120-L133`](../../../../../../../krrood/krrood-core/src/krrood/source_analysis/import_graph.py#L120-L133) (14 LOC)

```python
@classmethod
def from_packages(cls, *, package_directories: list[Path]) -> ModuleGraph
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `package_directories`: `list[Path]` — The directories of the distribution's top-level packages.

**Returns:** `ModuleGraph` — The graph of every module in them.

**Implementation Details:**
- Key calls: `cls`, `package_directory.rglob`, `path.relative_to(package_directory.parent).with_suffix`, `path.relative_to`, `'.'.join`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/core_boundary.py:176 (CoreBoundary.from_pyproject_json_data)`, `krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:365 (RepositoryTestSuite.module_graph)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_realization_split.py:102 (core_boundary_over_every_krrood_module)`

#### `ModuleGraph.module_name`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/source_analysis/import_graph.py:L135-L144`](../../../../../../../krrood/krrood-core/src/krrood/source_analysis/import_graph.py#L135-L144) (10 LOC)

```python
def module_name(self, *, path: Path) -> str | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `path`: `Path` — A Python source file.

**Returns:** `str | None` — The dotted name of the module it holds, or none if it is not one of the distribution's modules.

**Implementation Details:**
- Key calls: `next`, `self.paths.items`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/core_boundary.py:393 (CoreBoundaryChecker.violations)`

#### `ModuleGraph.imports`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/source_analysis/import_graph.py:L147-L164`](../../../../../../../krrood/krrood-core/src/krrood/source_analysis/import_graph.py#L147-L164) (18 LOC)

```python
@functools.cache
def imports(self, *, module: str) -> tuple[ModuleImport, ...]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `module`: `str` — The dotted name of one of the distribution's modules.

**Returns:** `tuple[ModuleImport, ...]` — Every module that loading it loads directly, parent packages included.

**Implementation Details:**
- Key calls: `tuple`, `ModuleImport`, `self.loaded_modules`, `module.rpartition`, `finder.visit`, `ast.parse`, `path.read_text`, `str`, `ModuleLevelImportFinder`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/core_boundary.py:316 (CoreBoundary.distributions_loaded_beyond_core)`, `krrood/krrood-development-tools/src/krrood/development_tools/agents/core_boundary.py:397 (CoreBoundaryChecker.violations)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_realization_split.py:65 (RealizationLibraries.distributions)`

#### `ModuleGraph.loaded_modules`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/source_analysis/import_graph.py:L166-L198`](../../../../../../../krrood/krrood-core/src/krrood/source_analysis/import_graph.py#L166-L198) (33 LOC)

```python
def loaded_modules(self, *, statement: ast.Import | ast.ImportFrom, package: str) -> list[str]
```

**Explanation:** Computes the ordered, deduplicated list of module names that executing a single `ast.Import` or `ast.ImportFrom` `statement` inside `package` loads at runtime. For `ast.ImportFrom`, it resolves relative dot levels against `package` and includes `f"{base}.{alias.name}"` whenever that name corresponds to a known module in `self.paths`; for every module inside `self.top_level_packages`, it expands all existing ancestor package prefixes while collapsing external imports to their top-level distribution name.

**Parameters:**
- `statement`: `ast.Import | ast.ImportFrom` — An import statement.
- `package`: `str` — The package of the module holding the statement.

**Returns:** `list[str]` — The modules the statement loads: each imported module, the packages above it and, for a `from` import, every imported name that is a module.

**Implementation Details:**
- Key calls: `list`, `dict.fromkeys`, `name.split`, `loaded.append`, `loaded.extend`, `'.'.join`, `range`, `len`, `isinstance`, `package.rsplit`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/source_analysis/import_graph.py:163 (ModuleGraph.imports)`, `krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:516 (RepositoryTestSuite.imported_modules)`

#### `ModuleGraph.top_level_packages`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/source_analysis/import_graph.py:L201-L205`](../../../../../../../krrood/krrood-core/src/krrood/source_analysis/import_graph.py#L201-L205) (5 LOC)

```python
@cached_property
def top_level_packages(self) -> set[str]
```

**Explanation:** The top-level packages of the distribution.

**Returns:** `set[str]` — Returns `{name.partition('.')[0] for name in self.paths}`.

**Implementation Details:**
- Key calls: `name.partition`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/source_analysis/import_graph.py:190 (ModuleGraph.loaded_modules)`
