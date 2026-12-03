[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-core`)](../../../README.md)

# Module `krrood.source_analysis.import_scope`

- **Source:** [`krrood/krrood-core/src/krrood/source_analysis/import_scope.py`](../../../../../../../krrood/krrood-core/src/krrood/source_analysis/import_scope.py) (520 lines)
- **Package / Subpackage:** `krrood/krrood-core`
- **Definitions:** 2 classes, 12 top-level functions, 19 total functions/methods (19 active, 0 test-only, 0 unreferenced)

## Overview

Builds runtime name-binding scopes by parsing a Python file, source string, or AST and executing its module-level imports (`get_scope_from_imports`, `bind_imports`, `module_level_imports`, `type_checking_imports`, `get_and_import_module`, `get_module_object`). Supports lazy execution of `if TYPE_CHECKING:` imports via `DeferredImport` and `DeferredImportScope(Mapping)` so type-hint resolution in `krrood.class_diagrams.utils` only imports type-checking modules when a forward reference actually requests a name they bind, while tolerating circular or not-yet-generated modules with deduplicated debug logging.

> **Module docstring:** The names a source file's imports bind, built by running the imports.

## Contents

- **Top-Level Functions:** [`get_scope_from_imports[overload]`](#get_scope_from_importsoverload), [`get_scope_from_imports[overload]`](#get_scope_from_importsoverload), [`get_scope_from_imports`](#get_scope_from_imports), [`bind_imports`](#bind_imports), [`module_level_imports`](#module_level_imports), [`type_checking_imports`](#type_checking_imports), [`get_and_import_module`](#get_and_import_module), [`get_module_object`](#get_module_object), [`_resolve_relative_import`](#_resolve_relative_import), [`_handle_import_node`](#_handle_import_node), [`_log_unresolvable_import_once`](#_log_unresolvable_import_once), [`_handle_import_from_node`](#_handle_import_from_node)
- **Classes:** [`DeferredImport`](#class-deferredimport) (1 methods), [`DeferredImportScope`](#class-deferredimportscope) (6 methods)

## Top-Level Functions

### `get_scope_from_imports[overload]`

- **Kind:** `overload` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/source_analysis/import_scope.py:L27-L37`](../../../../../../../krrood/krrood-core/src/krrood/source_analysis/import_scope.py#L27-L37) (11 LOC)

```python
@overload
def get_scope_from_imports(file_path: str | None=None, tree: ast.AST | None=None, package_name: str | None=None, source: str | None=None, *, defers_type_checking_imports: Literal[False]=False) -> dict[str, Any]
```

**Explanation:** The imports of the file or tree, all run.

**Parameters:**
- `file_path`: `str | None` = `None`
- `tree`: `ast.AST | None` = `None`
- `package_name`: `str | None` = `None`
- `source`: `str | None` = `None`
- `defers_type_checking_imports`: `Literal[False]` = `False`

**Returns:** `dict[str, Any]`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (7 sites) (cross-pkg: 0, intra-pkg: 7, dynamic: 0, tests: 19)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/utils.py:459 (_scope_from_imports_by_mtime)`, `krrood/krrood-core/src/krrood/class_diagrams/utils.py:478 (_cached_scope_from_imports)`, `krrood/krrood-core/src/krrood/class_diagrams/utils.py:528 (_fallback_scope_for_import_generation)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:275 (Expert._load_answers_from_python)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1055 (RDRWithCodeWriter.update_from_python)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1061 (RDRWithCodeWriter.update_from_python)` (+1 more)
- Test references: `test/krrood_test/test_class_diagram/test_deferred_import_scope.py:25 (test_deferred_type_checking_import_runs_only_when_its_name_is_looked_up)`, `test/krrood_test/test_ripple_down_rules/test_utils.py:25 (UtilsTestCase.test_extract_imports_from_file)`, `test/krrood_test/test_source_analysis/test_get_scope_from_imports.py:45 (test_get_scope_from_imports_basic)`, `test/krrood_test/test_source_analysis/test_get_scope_from_imports.py:52 (test_get_scope_from_imports_from)`, `test/krrood_test/test_source_analysis/test_get_scope_from_imports.py:59 (test_get_scope_from_imports_wildcard)` (+14 more)

### `get_scope_from_imports[overload]`

- **Kind:** `overload` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/source_analysis/import_scope.py:L41-L51`](../../../../../../../krrood/krrood-core/src/krrood/source_analysis/import_scope.py#L41-L51) (11 LOC)

```python
@overload
def get_scope_from_imports(file_path: str | None=None, tree: ast.AST | None=None, package_name: str | None=None, source: str | None=None, *, defers_type_checking_imports: Literal[True]) -> DeferredImportScope
```

**Explanation:** The imports of the file or tree, those under `TYPE_CHECKING` deferred.

**Parameters:**
- `file_path`: `str | None` = `None`
- `tree`: `ast.AST | None` = `None`
- `package_name`: `str | None` = `None`
- `source`: `str | None` = `None`
- `defers_type_checking_imports`: `Literal[True]`

**Returns:** `DeferredImportScope`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (7 sites) (cross-pkg: 0, intra-pkg: 7, dynamic: 0, tests: 19)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/utils.py:459 (_scope_from_imports_by_mtime)`, `krrood/krrood-core/src/krrood/class_diagrams/utils.py:478 (_cached_scope_from_imports)`, `krrood/krrood-core/src/krrood/class_diagrams/utils.py:528 (_fallback_scope_for_import_generation)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:275 (Expert._load_answers_from_python)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1055 (RDRWithCodeWriter.update_from_python)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1061 (RDRWithCodeWriter.update_from_python)` (+1 more)
- Test references: `test/krrood_test/test_class_diagram/test_deferred_import_scope.py:25 (test_deferred_type_checking_import_runs_only_when_its_name_is_looked_up)`, `test/krrood_test/test_ripple_down_rules/test_utils.py:25 (UtilsTestCase.test_extract_imports_from_file)`, `test/krrood_test/test_source_analysis/test_get_scope_from_imports.py:45 (test_get_scope_from_imports_basic)`, `test/krrood_test/test_source_analysis/test_get_scope_from_imports.py:52 (test_get_scope_from_imports_from)`, `test/krrood_test/test_source_analysis/test_get_scope_from_imports.py:59 (test_get_scope_from_imports_wildcard)` (+14 more)

### `get_scope_from_imports`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/source_analysis/import_scope.py:L54-L109`](../../../../../../../krrood/krrood-core/src/krrood/source_analysis/import_scope.py#L54-L109) (56 LOC)

```python
def get_scope_from_imports(file_path: str | None=None, tree: ast.AST | None=None, package_name: str | None=None, source: str | None=None, *, defers_type_checking_imports: bool=False) -> dict[str, Any] | DeferredImportScope
```

**Explanation:** Parses a Python file (`file_path`), source string (`source`), or pre-parsed `ast.AST` (`tree`)—raising `SourceDataNotProvided` if all three are `None`—and constructs a runtime namespace mapping imported names to their live Python objects via `bind_imports`. When `defers_type_checking_imports=True`, it returns a lazy `DeferredImportScope` whose `if TYPE_CHECKING:` imports are deferred until a consumer looks up a name they bind, preventing circular imports and heavy optional dependencies during `ClassDiagram` type-hint resolution.

**Contract (Docstring):** Create a scope dictionary from imports in a Python file or an AST tree.

An import in an `if TYPE_CHECKING:` block whose module cannot be imported
contributes no names; elsewhere, a plain `import` of such a module raises.

**Parameters:**
- `file_path`: `str | None` = `None` — The path to the Python file to extract imports from.
- `tree`: `ast.AST | None` = `None` — An AST tree to extract imports from. If provided, file_path is ignored.
- `package_name`: `str | None` = `None` — The name of the package to use for relative imports.
- `source`: `str | None` = `None` — The source code to extract imports from. If provided, file_path and tree are ignored.
- `defers_type_checking_imports`: `bool` = `False` — Whether an import in an `if TYPE_CHECKING:` block waits until a name it binds is first looked up, so a module nothing asks for is never loaded.

**Returns:** `dict[str, Any] | DeferredImportScope` — A dictionary representing the scope with imported modules and their attributes, or the `DeferredImportScope` when imports are deferred.

**Implementation Details:**
- Key calls: `bind_imports`, `DeferredImportScope`, `ast.parse`, `open`, `f.read`, `SourceDataNotProvided`
- Raises: `SourceDataNotProvided`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (7 sites) (cross-pkg: 0, intra-pkg: 7, dynamic: 0, tests: 19)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/utils.py:459 (_scope_from_imports_by_mtime)`, `krrood/krrood-core/src/krrood/class_diagrams/utils.py:478 (_cached_scope_from_imports)`, `krrood/krrood-core/src/krrood/class_diagrams/utils.py:528 (_fallback_scope_for_import_generation)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:275 (Expert._load_answers_from_python)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1055 (RDRWithCodeWriter.update_from_python)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1061 (RDRWithCodeWriter.update_from_python)` (+1 more)
- Test references: `test/krrood_test/test_class_diagram/test_deferred_import_scope.py:25 (test_deferred_type_checking_import_runs_only_when_its_name_is_looked_up)`, `test/krrood_test/test_ripple_down_rules/test_utils.py:25 (UtilsTestCase.test_extract_imports_from_file)`, `test/krrood_test/test_source_analysis/test_get_scope_from_imports.py:45 (test_get_scope_from_imports_basic)`, `test/krrood_test/test_source_analysis/test_get_scope_from_imports.py:52 (test_get_scope_from_imports_from)`, `test/krrood_test/test_source_analysis/test_get_scope_from_imports.py:59 (test_get_scope_from_imports_wildcard)` (+14 more)

### `bind_imports`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/source_analysis/import_scope.py:L112-L153`](../../../../../../../krrood/krrood-core/src/krrood/source_analysis/import_scope.py#L112-L153) (42 LOC)

```python
def bind_imports(*, parsed_tree: ast.AST, file_path: str | None, package_name: str | None, scope: dict[str, Any], deferred_scope: DeferredImportScope | None=None) -> None
```

**Explanation:** Iterates all module-level import nodes yielded by `module_level_imports(parsed_tree)` and classifies those belonging to `if TYPE_CHECKING:` blocks via `type_checking_imports(parsed_tree)`. When `deferred_scope` is supplied, `TYPE_CHECKING` imports are appended as `DeferredImport` records instead of running immediately; otherwise plain `ast.Import` nodes dispatch to `_handle_import_node` (skipping unimportable `TYPE_CHECKING` modules) and `ast.ImportFrom` nodes dispatch to `_handle_import_from_node` while propagating any updated `package_name`.

**Contract (Docstring):** Run the module-level imports of a tree and bind the names they import in a scope.

**Parameters:**
- `parsed_tree`: `ast.AST` — The tree whose imports run.
- `file_path`: `str | None` — The file the tree was parsed from.
- `package_name`: `str | None` — The package that relative imports resolve against.
- `scope`: `dict[str, Any]` — The scope the imported names are bound in.
- `deferred_scope`: `DeferredImportScope | None` = `None` — Where the imports in `if TYPE_CHECKING:` blocks wait for a name they bind to be looked up. They run with the others when `None`.

**Returns:** `None`

**Implementation Details:**
- Key calls: `module_level_imports`, `deferred_scope.deferred_imports.append`, `DeferredImport`, `isinstance`, `_handle_import_node`, `_handle_import_from_node`, `set`, `type_checking_imports`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/source_analysis/import_scope.py:94 (get_scope_from_imports)`, `krrood/krrood-core/src/krrood/source_analysis/import_scope.py:103 (get_scope_from_imports)`

### `module_level_imports`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-core/src/krrood/source_analysis/import_scope.py:L272-L289`](../../../../../../../krrood/krrood-core/src/krrood/source_analysis/import_scope.py#L272-L289) (18 LOC)

```python
def module_level_imports(node: ast.AST) -> Iterator[ast.Import | ast.ImportFrom]
```

**Explanation:** Recursively yields all `ast.Import` and `ast.ImportFrom` statements that execute in module scope, descending into compound statements such as `if`, `try`, and `with` while pruning `FunctionDef`, `AsyncFunctionDef`, `ClassDef`, and `Lambda` subtrees whose imports are locally scoped. Used both internally by `bind_imports`/`type_checking_imports` and cross-package for static import analysis.

**Contract (Docstring):** Yield the import statements that bind names in the module namespace.

Imports inside functions, lambdas and class bodies are skipped, since the names they
bind are local to that body.

**Parameters:**
- `node`: `ast.AST` — The node whose statements are searched.

**Returns:** `Iterator[ast.Import | ast.ImportFrom]` — The module-level import statements, including those nested in compound statements such as `if TYPE_CHECKING:` or `try`.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Recursive implementation.
- Key calls: `ast.iter_child_nodes`, `isinstance`, `module_level_imports`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 2, dynamic: 0, tests: 0)
- Cross-package callers: `cognitive_robot_abstract_machine/orm_interfaces.py:214 (OrmInterface.dependencies)`
- Intra-package callers: `krrood/krrood-core/src/krrood/source_analysis/import_scope.py:132 (bind_imports)`, `krrood/krrood-core/src/krrood/source_analysis/import_scope.py:305 (type_checking_imports)`

### `type_checking_imports`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/source_analysis/import_scope.py:L292-L311`](../../../../../../../krrood/krrood-core/src/krrood/source_analysis/import_scope.py#L292-L311) (20 LOC)

```python
def type_checking_imports(node: ast.AST) -> Iterator[ast.Import | ast.ImportFrom]
```

**Explanation:** Yield the module-level import statements that only run while type checking.

**Parameters:**
- `node`: `ast.AST` — The node whose statements are searched.

**Returns:** `Iterator[ast.Import | ast.ImportFrom]` — The module-level import statements inside `if TYPE_CHECKING:` blocks, whether the condition names `TYPE_CHECKING` directly or as a module attribute.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Recursive implementation.
- Key calls: `ast.iter_child_nodes`, `isinstance`, `ast.unparse(child.test).rpartition`, `ast.unparse`, `module_level_imports`, `ast.Module`, `type_checking_imports`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/source_analysis/import_scope.py:130 (bind_imports)`

### `get_and_import_module`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/source_analysis/import_scope.py:L314-L342`](../../../../../../../krrood/krrood-core/src/krrood/source_analysis/import_scope.py#L314-L342) (29 LOC)

```python
def get_and_import_module(module_name: str, package_name: str | None) -> types.ModuleType
```

**Explanation:** Resolves and returns a live `types.ModuleType` for `module_name` (optionally relative to `package_name`). First checks `get_module_object` (`sys.modules` fast path), then calls `importlib.import_module(module_name, package=package_name)`, and on `ModuleNotFoundError` when `package_name` is set, computes the qualified name (via `importlib.util.resolve_name` for leading-dot names or `f"{package_name}.{module_name}"`) and retries lookup in `sys.modules` and `importlib.import_module`.

**Contract (Docstring):** Attempt to import a module with an optional package context and return the module or
raise.

**Parameters:**
- `module_name`: `str` — The name of the module to import.
- `package_name`: `str | None` — The package name to use for relative imports, or None for absolute imports.

**Returns:** `types.ModuleType` — The imported module.

**Implementation Details:**
- Key calls: `importlib.import_module`, `module_name.startswith`, `resolve_name`, `get_module_object`
- Raises: `ModuleNotFoundError` (If the module cannot be found.); `e`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/source_analysis/import_scope.py:429 (_handle_import_node)`, `krrood/krrood-core/src/krrood/source_analysis/import_scope.py:499 (_handle_import_from_node)`, `krrood/krrood-core/src/krrood/source_analysis/import_scope.py:495 (_handle_import_from_node)`

### `get_module_object`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/source_analysis/import_scope.py:L345-L361`](../../../../../../../krrood/krrood-core/src/krrood/source_analysis/import_scope.py#L345-L361) (17 LOC)

```python
def get_module_object(module_name: str, package_name: str | None=None) -> types.ModuleType | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `module_name`: `str` — The name of the module to import.
- `package_name`: `str | None` = `None` — The name of the package containing the module.

**Returns:** `types.ModuleType | None` — The imported module object.

**Implementation Details:**
- Key calls: `module_name.startswith`, `resolve_name`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/source_analysis/import_scope.py:327 (get_and_import_module)`

### `_resolve_relative_import`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/source_analysis/import_scope.py:L364-L406`](../../../../../../../krrood/krrood-core/src/krrood/source_analysis/import_scope.py#L364-L406) (43 LOC)

```python
def _resolve_relative_import(file_path: str | None, node: ast.ImportFrom, module_name: str | None, package_name: str | None) -> tuple[str | None, str | None]
```

**Explanation:** Translates a relative `ast.ImportFrom` statement (`node.level > 0`) anchored at `file_path` into an absolute `(resolved_module, resolved_package)` pair by stepping up `node.level` directories with `Path(os.path.join(...)).resolve()` and converting the filesystem path back to dotted notation via `get_import_path_from_path`. Silently falls back to the original `(module_name, package_name)` if filesystem resolution fails.

**Contract (Docstring):** Resolve relative import context and possibly adjust module and package names based
on file location.

**Parameters:**
- `file_path`: `str | None` — The path to the file containing the import statement.
- `node`: `ast.ImportFrom` — The import from node to process.
- `module_name`: `str | None` — The module name to resolve.
- `package_name`: `str | None` — The package name to use for relative imports.

**Returns:** `tuple[str | None, str | None]` — a tuple of (resolved_module_name, resolved_package_name).

**Implementation Details:**
- Key calls: `get_import_path_from_path`, `Path(os.path.join(file_path, *['..'] * node.level)).resolve`, `Path`, `os.path.join`, `Path(os.path.join(file_path, *['..'] * node.level, module_name)).resolve`, `str(module_rel_path).rfind`, `str`, `str(module_rel_path)[idx:].replace`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/source_analysis/import_scope.py:482 (_handle_import_from_node)`

### `_handle_import_node`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/source_analysis/import_scope.py:L409-L433`](../../../../../../../krrood/krrood-core/src/krrood/source_analysis/import_scope.py#L409-L433) (25 LOC)

```python
def _handle_import_node(node: ast.Import, scope: dict[str, Any], file_path: str | None, package_name: str | None, skips_unimportable_module: bool) -> None
```

**Explanation:** Processes each alias in a plain `ast.Import` node, importing the module via `get_and_import_module(alias.name, package_name)` and binding it into `scope[alias.asname or alias.name]`. On `ImportError`, it re-raises for normal runtime imports (`skips_unimportable_module=False`) or suppresses the failure with a deduplicated debug log via `_log_unresolvable_import_once` for `TYPE_CHECKING` imports.

**Contract (Docstring):** Process a standard import node and update the provided scope mapping.

**Parameters:**
- `node`: `ast.Import` — The import node to process.
- `scope`: `dict[str, Any]` — The scope mapping to update.
- `file_path`: `str | None` — The path to the file containing the import statement.
- `package_name`: `str | None` — The package name to use for relative imports.
- `skips_unimportable_module`: `bool` — Whether a module that cannot be imported contributes no name instead of raising.

**Returns:** `None`

**Implementation Details:**
- Key calls: `get_and_import_module`, `_log_unresolvable_import_once`, `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/source_analysis/import_scope.py:140 (bind_imports)`, `krrood/krrood-core/src/krrood/source_analysis/import_scope.py:214 (DeferredImportScope.run_deferred_imports_binding)`

### `_log_unresolvable_import_once`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/source_analysis/import_scope.py:L437-L457`](../../../../../../../krrood/krrood-core/src/krrood/source_analysis/import_scope.py#L437-L457) (21 LOC)

```python
@lru_cache(maxsize=None)
def _log_unresolvable_import_once(resolved_module_name: str | None, name: str, file_path: str | None, error_message: str) -> None
```

**Explanation:** Log, at most once per `(resolved_module_name, name, file_path)`, that a name could
not be imported while extracting a file's imports.

The identical failure repeats for every class that needs a name from a module still
initializing in a circular import, so the repeats collapse to one log line.

**Parameters:**
- `resolved_module_name`: `str | None` — The module the failed import targeted.
- `name`: `str` — The name that could not be bound from that module.
- `file_path`: `str | None` — The path of the file whose imports were being extracted.
- `error_message`: `str` — The message of the error that was raised.

**Returns:** `None`

**Implementation Details:**
- Key calls: `logger.debug`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-core/src/krrood/source_analysis/import_scope.py:433 (_handle_import_node)`, `krrood/krrood-core/src/krrood/source_analysis/import_scope.py:504 (_handle_import_from_node)`, `krrood/krrood-core/src/krrood/source_analysis/import_scope.py:518 (_handle_import_from_node)`
- Test references: `test/krrood_test/test_source_analysis/test_get_type_checking_imports.py:84 (test_repeated_unresolvable_type_checking_import_logs_only_once)`

### `_handle_import_from_node`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/source_analysis/import_scope.py:L460-L520`](../../../../../../../krrood/krrood-core/src/krrood/source_analysis/import_scope.py#L460-L520) (61 LOC)

```python
def _handle_import_from_node(node: ast.ImportFrom, scope: dict[str, Any], file_path: str | None, package_name: str | None) -> str | None
```

**Explanation:** Processes an `ast.ImportFrom` statement by resolving relative import context via `_resolve_relative_import`, importing the target module via `get_and_import_module` (with a `f"{resolved_package_name}.{resolved_module_name}"` fallback), and binding each requested alias (or merging `module.__dict__` on wildcard `*`) into `scope`. Any `ImportError` or `AttributeError` is logged once via `_log_unresolvable_import_once` without aborting remaining imports—critical when analyzing modules in circular-import states or referencing not-yet-generated code—and the updated `package_name` is returned.

**Contract (Docstring):** Process a from-import node and update the provided scope mapping.

A statement whose module cannot be imported contributes no names, so one that cannot
be bound does not cost the caller the others. A module a generator is about to write
is absent while it runs.

**Parameters:**
- `node`: `ast.ImportFrom` — The from-import node to process.
- `scope`: `dict[str, Any]` — The scope mapping to update.
- `file_path`: `str | None` — The path to the file containing the import statement.
- `package_name`: `str | None` — The package name to use for relative imports.

**Returns:** `str | None` — the (possibly) updated package_name to mimic original behavior.

**Implementation Details:**
- Key calls: `scope.update`, `getattr`, `_log_unresolvable_import_once`, `str`, `get_and_import_module`, `_resolve_relative_import`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/source_analysis/import_scope.py:148 (bind_imports)`, `krrood/krrood-core/src/krrood/source_analysis/import_scope.py:222 (DeferredImportScope.run_deferred_imports_binding)`

## Classes

### Class `DeferredImport`

**Source:** [`krrood/krrood-core/src/krrood/source_analysis/import_scope.py:L157-L184`](../../../../../../../krrood/krrood-core/src/krrood/source_analysis/import_scope.py#L157-L184) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

An import statement held back until a name it binds is looked up.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `node` | `ast.Import \| ast.ImportFrom` | *(required)* | The import statement. |
| `file_path` | `str \| None` | *(required)* | The file the statement was found in. |
| `package_name` | `str \| None` | *(required)* | The package that a relative import resolves against. |

#### `DeferredImport.binds`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/source_analysis/import_scope.py:L177-L184`](../../../../../../../krrood/krrood-core/src/krrood/source_analysis/import_scope.py#L177-L184) (8 LOC)

```python
def binds(self, *, name: str) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `name`: `str`

**Returns:** `bool` — Whether the statement binds *name*; a star import may bind any.

**Implementation Details:**
- Key calls: `any`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-core/src/krrood/source_analysis/import_scope.py:209 (DeferredImportScope.run_deferred_imports_binding)`

### Class `DeferredImportScope`

**Source:** [`krrood/krrood-core/src/krrood/source_analysis/import_scope.py:L188-L269`](../../../../../../../krrood/krrood-core/src/krrood/source_analysis/import_scope.py#L188-L269) | **Bases:** `Mapping[str, Any]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 8 prod, 0 test

A scope whose deferred import statements run when a name they bind is first looked
up.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `bound_names` | `dict[str, Any]` | `field(default_factory=dict)` | The names the statements run so far have bound. |
| `deferred_imports` | `list[DeferredImport]` | `field(default_factory=list)` | The statements that have not run yet. |

#### `DeferredImportScope.run_deferred_imports_binding`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/source_analysis/import_scope.py:L204-L227`](../../../../../../../krrood/krrood-core/src/krrood/source_analysis/import_scope.py#L204-L227) (24 LOC)

```python
def run_deferred_imports_binding(self, *, name: str) -> None
```

**Explanation:** Run the deferred statements that bind *name*, each at most once.

**Parameters:**
- `name`: `str`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.deferred_imports.remove`, `isinstance`, `_handle_import_node`, `_handle_import_from_node`, `deferred.binds`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/source_analysis/import_scope.py:247 (DeferredImportScope.__getitem__)`, `krrood/krrood-core/src/krrood/source_analysis/import_scope.py:256 (DeferredImportScope.__contains__)`

#### `DeferredImportScope.absorb`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/source_analysis/import_scope.py:L229-L238`](../../../../../../../krrood/krrood-core/src/krrood/source_analysis/import_scope.py#L229-L238) (10 LOC)

```python
def absorb(self, *, other: DeferredImportScope) -> None
```

**Explanation:** Take over the names *other* has bound and the statements it still defers.

**Parameters:**
- `other`: `DeferredImportScope`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.deferred_imports.extend`, `self.bound_names.update`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/utils.py:574 (get_object_by_name_from_another_object_in_same_module)`

#### `DeferredImportScope.__getitem__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-core/src/krrood/source_analysis/import_scope.py:L240-L248`](../../../../../../../krrood/krrood-core/src/krrood/source_analysis/import_scope.py#L240-L248) (9 LOC)

```python
def __getitem__(self, name: str) -> Any
```

**Explanation:** Retrieves an element or slice by key/index.

**Parameters:**
- `name`: `str`

**Returns:** `Any` — The object *name* is bound to, after running the deferred statements that bind it.

**Implementation Details:**
- Key calls: `self.run_deferred_imports_binding`
- Raises: `KeyError` (If no statement binds it.)

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `DeferredImportScope.__contains__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-core/src/krrood/source_analysis/import_scope.py:L250-L257`](../../../../../../../krrood/krrood-core/src/krrood/source_analysis/import_scope.py#L250-L257) (8 LOC)

```python
def __contains__(self, name: object) -> bool
```

**Explanation:** Tests membership (`in` operator) within this object.

**Parameters:**
- `name`: `object`

**Returns:** `bool` — Whether *name* is bound, after running the deferred statements that bind it.

**Implementation Details:**
- Key calls: `isinstance`, `self.run_deferred_imports_binding`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `DeferredImportScope.__iter__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-core/src/krrood/source_analysis/import_scope.py:L259-L263`](../../../../../../../krrood/krrood-core/src/krrood/source_analysis/import_scope.py#L259-L263) (5 LOC)

```python
def __iter__(self) -> Iterator[str]
```

**Explanation:** Returns an iterator over the elements of this object.

**Returns:** `Iterator[str]` — The names bound so far.

**Implementation Details:**
- Key calls: `iter`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `DeferredImportScope.__len__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-core/src/krrood/source_analysis/import_scope.py:L265-L269`](../../../../../../../krrood/krrood-core/src/krrood/source_analysis/import_scope.py#L265-L269) (5 LOC)

```python
def __len__(self) -> int
```

**Explanation:** Returns the number of elements/items held by this object.

**Returns:** `int` — The number of names bound so far.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
