[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-development-tools`)](../../../../README.md)

# Module `krrood.development_tools.agents.core_boundary`

- **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/core_boundary.py`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/core_boundary.py) (412 lines)
- **Package / Subpackage:** `krrood/krrood-development-tools`
- **Definitions:** 4 classes, 0 top-level functions, 12 total functions/methods (11 active, 1 test-only, 0 unreferenced)

## Overview

Implements `CoreBoundary` and `CoreBoundaryChecker` to enforce `[tool.krrood.core-boundary]` rules declared in `pyproject.toml`. Builds a `ModuleGraph` over top-level packages, computes transitive distribution requirement closures via `importlib.metadata`, and flags any module-level import inside a core module that pulls in non-core modules or disallowed external distributions.

> **Module docstring:** Finds the imports that cross a distribution's core boundary when a module is loaded.

## Contents

- **Classes:** [`DeclarationFile`](#class-declarationfile) (0 methods), [`PyprojectKey`](#class-pyprojectkey) (0 methods), [`CoreBoundary`](#class-coreboundary) (11 methods), [`CoreBoundaryChecker`](#class-coreboundarychecker) (1 methods)

## Classes

### Class `DeclarationFile`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/core_boundary.py:L28-L42`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/core_boundary.py#L28-L42) | **Bases:** `PathEnumeration` | **Class references:** 6 prod, 4 test

The files that declare a distribution and its packages, relative to the
distribution's directory.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PyprojectKey`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/core_boundary.py:L45-L98`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/core_boundary.py#L45-L98) | **Bases:** `StrEnum` | **Class references:** 15 prod, 0 test

The keys read from a `pyproject.toml`.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `CoreBoundary`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/core_boundary.py:L105-L371`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/core_boundary.py#L105-L371) | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 1 prod, 12 test

A distribution's core and the distributions core may load, as its
`pyproject.toml` declares them in `[tool.krrood.core-boundary]`.

Every module of the distribution outside `core` is not core.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `distribution` | `str` | *(required)* | The normalized name of the distribution. |
| `core` | `list[str]` | *(required)* | The dotted names of the packages and modules core consists of. |
| `dependencies` | `list[str]` | *(required)* | The distributions core may load, without what they require in turn; empty when the declaration lists none. |
| `extras_by_distribution` | `dict[str, list[str]]` | *(required)* | The extras requiring each distribution, keyed by its normalized name. |
| `graph` | `ModuleGraph` | *(required)* | The distribution's modules. |

#### `CoreBoundary.from_pyproject_json_data`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/core_boundary.py:L140-L181`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/core_boundary.py#L140-L181) (42 LOC)

```python
@classmethod
def from_pyproject_json_data(cls, *, pyproject: dict[str, Any], directory: Path) -> CoreBoundary | None
```

**Explanation:** Constructs a `CoreBoundary` from a parsed `pyproject.toml` dictionary and its parent `directory`, returning `None` if `[tool.krrood.core-boundary].core` is absent. Extracts canonicalized distribution name, `core` module prefixes, allowed `dependencies`, reverse mapping of optional-dependency `extras_by_distribution`, and builds a `ModuleGraph` over every top-level package rooted in `src/` (or `directory` directly).

**Parameters:**
- `pyproject`: `dict[str, Any]` — The parsed content of a `pyproject.toml`.
- `directory`: `Path` — The directory holding it.

**Returns:** `CoreBoundary | None` — The boundary it declares, or none if it declares no core.

**Implementation Details:**
- Key calls: `cls`, `canonicalize_name`, `declaration.get`, `ModuleGraph.from_packages`, `sorted`, `(directory / DeclarationFile.SOURCE_DIRECTORY).is_dir`, `module.partition`, `project.get(PyprojectKey.OPTIONAL_DEPENDENCIES, {}).items`, `project.get`, `extras_by_distribution.setdefault(canonicalize_name(Requirement(requirement).name), []).append` (+5 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/core_boundary.py:190 (CoreBoundary.from_pyproject)`

#### `CoreBoundary.from_pyproject`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/core_boundary.py:L185-L192`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/core_boundary.py#L185-L192) (8 LOC)

```python
@staticmethod
@functools.cache
def from_pyproject(*, path: Path) -> CoreBoundary | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `path`: `Path` — A `pyproject.toml`.

**Returns:** `CoreBoundary | None` — The boundary it declares, or none if it declares no core.

**Implementation Details:**
- Key calls: `CoreBoundary.from_pyproject_json_data`, `tomllib.loads`, `path.read_text`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/core_boundary.py:209 (CoreBoundary.from_enclosed_python_source_file)`
- Test references: `test/krrood_test/test_core_boundary/test_core_boundary.py:31 (krrood_core_boundary)`, `test/krrood_test/test_development_tools/test_core_boundary_checker.py:69 (test_a_module_outside_core_reports_what_it_loads_through_its_imports)`

#### `CoreBoundary.from_enclosed_python_source_file`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/core_boundary.py:L195-L209`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/core_boundary.py#L195-L209) (15 LOC)

```python
@classmethod
def from_enclosed_python_source_file(cls, *, path: Path) -> CoreBoundary | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `path`: `Path` — A Python source file.

**Returns:** `CoreBoundary | None` — The boundary the nearest `pyproject.toml` above it declares, or none if there is none or it declares no core.

**Implementation Details:**
- Key calls: `cls.from_pyproject`, `next`, `(directory / DeclarationFile.PYPROJECT).is_file`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/core_boundary.py:390 (CoreBoundaryChecker.violations)`

#### `CoreBoundary.core_modules`

- **Kind:** `cached_property` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/core_boundary.py:L212-L218`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/core_boundary.py#L212-L218) (7 LOC)

```python
@cached_property
def core_modules(self) -> list[str]
```

**Explanation:** The dotted names of every module of core.

**Returns:** `list[str]` — Returns `[module for module in self.graph.paths if self.includes_module(module=module)]`.

**Implementation Details:**
- Key calls: `self.includes_module`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (3 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Test references: `test/krrood_test/test_core_boundary/test_core_boundary.py:48 (test_no_core_module_imports_outside_core)`, `test/krrood_test/test_core_boundary/test_core_boundary.py:126 (test_loading_core_loads_only_the_distributions_its_import_graph_predicts)`, `test/krrood_test/test_core_boundary/test_core_boundary.py:145 (test_loading_core_loads_only_the_distributions_its_import_graph_predicts)`

#### `CoreBoundary.includes_module`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/core_boundary.py:L220-L231`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/core_boundary.py#L220-L231) (12 LOC)

```python
def includes_module(self, *, module: str) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `module`: `str` — The dotted name of one of the distribution's modules.

**Returns:** `bool` — Whether it is part of core: one of `core`, a module below one, or a package above one, which loading it loads.

**Implementation Details:**
- Key calls: `any`, `module.startswith`, `core_module.startswith`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/core_boundary.py:217 (CoreBoundary.core_modules)`, `krrood/krrood-development-tools/src/krrood/development_tools/agents/core_boundary.py:334 (CoreBoundary.describe_violations_to_core_boundary_in_loaded_modules)`, `krrood/krrood-development-tools/src/krrood/development_tools/agents/core_boundary.py:394 (CoreBoundaryChecker.violations)`

#### `CoreBoundary.allowed_distributions`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/core_boundary.py:L234-L241`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/core_boundary.py#L234-L241) (8 LOC)

```python
@cached_property
def allowed_distributions(self) -> set[str]
```

**Explanation:** The normalized names of the distribution itself, of `dependencies` and of
every installed distribution they require.

**Returns:** `set[str]` — Returns `{self.distribution} | self.requirement_closure(distributions=set(self.dependencies))`.

**Implementation Details:**
- Key calls: `self.requirement_closure`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/core_boundary.py:297 (CoreBoundary.disallowed_distributions)`
- Test references: `test/krrood_test/test_core_boundary/test_core_boundary.py:150 (test_loading_core_loads_only_the_distributions_its_import_graph_predicts)`, `test/krrood_test/test_eql/test_verbalization/test_realization_split.py:76 (RealizationLibraries.distributions)`

#### `CoreBoundary.requirement_closure`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/core_boundary.py:L244-L271`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/core_boundary.py#L244-L271) (28 LOC)

```python
@staticmethod
def requirement_closure(*, distributions: set[str]) -> set[str]
```

**Explanation:** Computes the transitive closure of canonicalized distribution names starting from `distributions` using `importlib.metadata.distributions()`. Performs a worklist traversal over each installed distribution's `requires` entries, following only unconditional requirements or markers evaluating true for `{"extra": ""}` so optional extras do not leak into core's allowed dependency set.

**Parameters:**
- `distributions`: `set[str]` — Names of distributions.

**Returns:** `set[str]` — Their normalized names and those of every installed distribution they require, directly or in turn, without extras.

**Implementation Details:**
- Key calls: `pending.pop`, `closure.add`, `pending.extend`, `canonicalize_name`, `map`, `requirement.marker.evaluate`, `set`, `importlib.metadata.distributions`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/core_boundary.py:239 (CoreBoundary.allowed_distributions)`
- Test references: `test/krrood_test/test_core_boundary/test_core_boundary.py:141 (test_loading_core_loads_only_the_distributions_its_import_graph_predicts)`, `test/krrood_test/test_eql/test_verbalization/test_realization_split.py:75 (RealizationLibraries.distributions)`

#### `CoreBoundary.distributions_by_package`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/core_boundary.py:L274-L283`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/core_boundary.py#L274-L283) (10 LOC)

```python
@cached_property
def distributions_by_package(self) -> dict[str, list[str]]
```

**Explanation:** The installed distributions providing each top-level package. A top-level package
the distribution's modules are in is attributed to the distribution alone, even
when it is a namespace package other distributions share.

**Returns:** `dict[str, list[str]]` — Returns `importlib.metadata.packages_distributions() | {package: [self.distribution] for package in own_packages}`.

**Implementation Details:**
- Key calls: `importlib.metadata.packages_distributions`, `module.partition`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/core_boundary.py:295 (CoreBoundary.disallowed_distributions)`
- Test references: `test/krrood_test/test_core_boundary/test_core_boundary.py:135 (test_loading_core_loads_only_the_distributions_its_import_graph_predicts)`

#### `CoreBoundary.disallowed_distributions`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/core_boundary.py:L285-L299`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/core_boundary.py#L285-L299) (15 LOC)

```python
def disallowed_distributions(self, *, package: str) -> set[str]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `package`: `str` — A top-level package outside the distribution.

**Returns:** `set[str]` — The normalized names of the installed distributions providing it that core may not load; empty for the standard library.

**Implementation Details:**
- Key calls: `canonicalize_name`, `set`, `self.distributions_by_package.get`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/core_boundary.py:320 (CoreBoundary.distributions_loaded_beyond_core)`, `krrood/krrood-development-tools/src/krrood/development_tools/agents/core_boundary.py:340 (CoreBoundary.describe_violations_to_core_boundary_in_loaded_modules)`, `krrood/krrood-development-tools/src/krrood/development_tools/agents/core_boundary.py:337 (CoreBoundary.describe_violations_to_core_boundary_in_loaded_modules)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_realization_split.py:70 (RealizationLibraries.distributions)`, `test/krrood_test/test_eql/test_verbalization/test_realization_split.py:87 (RealizationLibraries.packages)`

#### `CoreBoundary.distributions_loaded_beyond_core`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/core_boundary.py:L302-L321`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/core_boundary.py#L302-L321) (20 LOC)

```python
@functools.cache
def distributions_loaded_beyond_core(self, *, module: str) -> frozenset[str]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `module`: `str` — The dotted name of one of the distribution's modules.

**Returns:** `frozenset[str]` — The disallowed distributions that loading it loads, through any chain of module-level imports.

**Implementation Details:**
- Key calls: `frozenset`, `pending.pop`, `visited.add`, `self.graph.imports`, `pending.append`, `self.disallowed_distributions`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/core_boundary.py:345 (CoreBoundary.describe_violations_to_core_boundary_in_loaded_modules)`
- Test references: `test/krrood_test/test_core_boundary/test_core_boundary.py:144 (test_loading_core_loads_only_the_distributions_its_import_graph_predicts)`, `test/krrood_test/test_development_tools/test_core_boundary_checker.py:73 (test_a_module_outside_core_reports_what_it_loads_through_its_imports)`

#### `CoreBoundary.describe_violations_to_core_boundary_in_loaded_modules`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/core_boundary.py:L323-L371`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/core_boundary.py#L323-L371) (49 LOC)

```python
def describe_violations_to_core_boundary_in_loaded_modules(self, *, loaded: list[str]) -> str | None
```

**Explanation:** Evaluates the list of `loaded` module names produced by a single top-level import statement inside a core module and returns a human-readable violation explanation or `None` if compliant. First checks whether any loaded internal module lies outside `self.core` (reporting transitive disallowed distributions loaded via `distributions_loaded_beyond_core`), then checks external packages via `disallowed_distributions`, annotating which optional extra installs them when known.

**Parameters:**
- `loaded`: `list[str]` — The modules one import statement of a core module loads.

**Returns:** `str | None` — Why running the statement when the module is loaded breaks the boundary, or none if it does not.

**Implementation Details:**
- Key calls: `', '.join`, `sorted`, `self.extras_by_distribution.get`, `set().union`, `set`, `external.values`, `self.distributions_loaded_beyond_core`, `self.disallowed_distributions`, `self.includes_module`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/core_boundary.py:401 (CoreBoundaryChecker.violations)`

### Class `CoreBoundaryChecker`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/core_boundary.py:L378-L412`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/core_boundary.py#L378-L412) | **Bases:** `CodeRuleChecker` | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 2 prod, 6 test

Finds the imports a core module runs when it is loaded that load a module outside
core or a distribution core may not load.

The boundary is read from the nearest `pyproject.toml` above the file, as
`CoreBoundary` describes; a file of no declared core is not checked.

#### `CoreBoundaryChecker.violations`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/core_boundary.py:L388-L412`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/core_boundary.py#L388-L412) (25 LOC)

```python
@override
def violations(self, *, path: Path) -> Iterator[CodeRuleViolation]
```

**Explanation:** Implements `CodeRuleChecker.violations` for a Python source `path`: resolves the nearest enclosing `CoreBoundary` from parent `pyproject.toml` files, verifies the file belongs to `boundary.core`, groups all module-level imports from `boundary.graph.imports()` by their AST statement, and yields a `CodeRuleViolation` (advising local function-scoped imports) for every statement that violates the core boundary.

**Parameters:**
- `path`: `Path` — A Python source file.

**Returns:** `Iterator[CodeRuleViolation]` — Every place in it that breaks the rule.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `loaded_by_statement.items`, `boundary.describe_violations_to_core_boundary_in_loaded_modules`, `CodeRuleViolation`, `boundary.graph.imports`, `loaded_by_statement.setdefault(loaded.statement, []).append`, `loaded_by_statement.setdefault`, `boundary.includes_module`, `boundary.graph.module_name`, `CoreBoundary.from_enclosed_python_source_file`, `path.resolve`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.development_tools.agents.checker.CodeRuleChecker.violations) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Overrides: `krrood.development_tools.agents.checker.CodeRuleChecker.violations`
- Test references: `test/krrood_test/test_core_boundary/test_core_boundary.py:49 (test_no_core_module_imports_outside_core)`, `test/krrood_test/test_development_tools/test_core_boundary_checker.py:50 (test_every_import_crossing_the_boundary_is_reported)`, `test/krrood_test/test_development_tools/test_core_boundary_checker.py:65 (test_imports_inside_the_boundary_are_not_reported)`
