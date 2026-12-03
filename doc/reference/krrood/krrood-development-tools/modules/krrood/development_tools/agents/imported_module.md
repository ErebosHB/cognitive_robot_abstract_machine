[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-development-tools`)](../../../../README.md)

# Module `krrood.development_tools.agents.imported_module`

- **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/imported_module.py`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/imported_module.py) (137 lines)
- **Package / Subpackage:** `krrood/krrood-development-tools`
- **Definitions:** 3 classes, 0 top-level functions, 6 total functions/methods (6 active, 0 test-only, 0 unreferenced)

## Overview

Defines `ImportedModule` (which safely imports a checked Python file as a runtime `ModuleType`, resolves nested class scopes, and checks `ABCMeta.__abstractmethods__` inheritance) and `InstalledCode` (which identifies stdlib/site-packages classes via `sysconfig.get_paths()` to detect overrides of third-party base methods).

> **Module docstring:** A checked source file as the module Python imports, for the checks that need the classes
it defines and not only its syntax.

## Contents

- **Classes:** [`ImportedModule`](#class-importedmodule) (3 methods), [`InstallationDirectory`](#class-installationdirectory) (0 methods), [`InstalledCode`](#class-installedcode) (3 methods)

## Classes

### Class `ImportedModule`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/imported_module.py:L24-L83`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/imported_module.py#L24-L83) | **Decorators:** `@dataclass(frozen=True, kw_only=True)` | **Class references:** 7 prod, 0 test

A source file as the module Python imports it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `path` | `Path` | *(required)* | The source file of the module. |

#### `ImportedModule.module`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/imported_module.py:L35-L52`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/imported_module.py#L35-L52) (18 LOC)

```python
@cached_property
def module(self) -> ModuleType | None
```

**Explanation:** The module imported from `path`; none when it cannot be imported.

**Returns:** `ModuleType | None`

**Implementation Details:**
- Key calls: `Path(module.__file__).resolve`, `Path`, `self.path.resolve`, `importlib.import_module`, `name.removesuffix`, `get_import_path_from_path`, `str`, `make_path_importable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 17, tests: 10)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/imported_module.py:60 (ImportedModule.class_named)`, `krrood/krrood-development-tools/src/krrood/development_tools/agents/imported_module.py:62 (ImportedModule.class_named)`
- Test references: `test/krrood_test/test_development_tools/test_agents_instructions.py:296 (test_the_file_lists_the_project_sections_after_the_shipped_ones)`, `test/krrood_test/test_development_tools/test_agents_instructions.py:316 (test_a_package_lists_the_sections_its_modules_define_alphabetically)`, `test/krrood_test/test_development_tools/test_agents_instructions.py:347 (test_the_project_rules_can_import_the_modules_of_their_repository)`, `test/krrood_test/test_development_tools/test_agents_instructions.py:361 (test_the_project_rules_module_is_imported_once)`, `test/krrood_test/test_development_tools/test_agents_instructions.py:357 (test_the_project_rules_module_is_imported_once)` (+5 more)

#### `ImportedModule.class_named`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/imported_module.py:L54-L67`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/imported_module.py#L54-L67) (14 LOC)

```python
def class_named(self, *, scope: tuple[str, ...] | None) -> type | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `scope`: `tuple[str, ...] | None` — The names of a class and the classes enclosing it; none for a class defined inside a function.

**Returns:** `type | None` — The class; none when it cannot be found.

**Implementation Details:**
- Key calls: `vars(found).get`, `vars`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/docstring_presence.py:121 (MissingDocstringChecker.is_exempt_method)`, `krrood/krrood-development-tools/src/krrood/development_tools/agents/imported_module.py:77 (ImportedModule.implements_abstract_method)`, `krrood/krrood-development-tools/src/krrood/development_tools/agents/positional_parameters.py:171 (PositionalFieldsChecker.violations)`, `krrood/krrood-development-tools/src/krrood/development_tools/agents/positional_parameters.py:255 (PositionalParametersChecker.violations)`

#### `ImportedModule.implements_abstract_method`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/imported_module.py:L69-L83`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/imported_module.py#L69-L83) (15 LOC)

```python
def implements_abstract_method(self, *, scope: tuple[str, ...] | None, method_name: str) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `scope`: `tuple[str, ...] | None` — The names of a class and the classes enclosing it.
- `method_name`: `str` — The name of a method of the class.

**Returns:** `bool` — Whether the first base class defining *method_name* leaves it abstract.

**Implementation Details:**
- Key calls: `self.class_named`, `vars`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/docstring_presence.py:123 (MissingDocstringChecker.is_exempt_method)`

### Class `InstallationDirectory`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/imported_module.py:L89-L97`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/imported_module.py#L89-L97) | **Bases:** `StrEnum` | **Class references:** 1 prod, 0 test

The `sysconfig.get_paths` keys of the directories installed code lies in.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `InstalledCode`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/imported_module.py:L101-L137`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/imported_module.py#L101-L137) | **Decorators:** `@dataclass(frozen=True, kw_only=True)` | **Class references:** 2 prod, 0 test

The standard library and the packages installed for the running interpreter, as
opposed to the code of the repository being checked.

#### `InstalledCode.directories`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/imported_module.py:L108-L113`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/imported_module.py#L108-L113) (6 LOC)

```python
@cached_property
def directories(self) -> tuple[Path, ...]
```

**Explanation:** The directories the standard library and the installed packages lie in.

**Returns:** `tuple[Path, ...]` — Returns `tuple((Path(paths[key]).resolve() for key in InstallationDirectory))`.

**Implementation Details:**
- Key calls: `tuple`, `Path(paths[key]).resolve`, `Path`, `sysconfig.get_paths`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/imported_module.py:127 (InstalledCode.contains)`

#### `InstalledCode.contains`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/imported_module.py:L115-L127`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/imported_module.py#L115-L127) (13 LOC)

```python
def contains(self, *, cls: type) -> bool
```

**Explanation:** Implementation defined in source.

**Returns:** `bool` — Whether *cls* is built into the interpreter or defined in a module under `directories`.

**Implementation Details:**
- Key calls: `any`, `path.is_relative_to`, `Path(file).resolve`, `Path`, `vars(module).get`, `vars`, `sys.modules.get`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/imported_module.py:135 (InstalledCode.defines_inherited_method)`

#### `InstalledCode.defines_inherited_method`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/imported_module.py:L129-L137`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/imported_module.py#L129-L137) (9 LOC)

```python
def defines_inherited_method(self, *, cls: type, method_name: str) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `method_name`: `str`

**Returns:** `bool` — Whether a base class of *cls* that is installed code defines *method_name*.

**Implementation Details:**
- Key calls: `any`, `vars`, `self.contains`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/positional_parameters.py:317 (PositionalParametersChecker.may_be_called_positionally)`
