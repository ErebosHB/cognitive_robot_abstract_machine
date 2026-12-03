[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-code-generation`)](../../../README.md)

# Module `krrood.code_generation.module_generation`

- **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/module_generation.py`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/module_generation.py) (122 lines)
- **Package / Subpackage:** `krrood/krrood-code-generation`
- **Definitions:** 2 classes, 0 top-level functions, 5 total functions/methods (3 active, 2 test-only, 0 unreferenced)

## Overview

Implements `DataclassRenderer` and `ModuleRenderer` to materialize dynamically created or in-memory dataclasses into a Python module file rendered via `python_module.py.jinja` and formatted with `run_black_on_file`. Collects base-class names and required module imports, distinguishing dynamic classes from persistent module-defined classes.

> **Module docstring:** Rendering of dataclasses created in memory into Python modules.

## Contents

- **Classes:** [`DataclassRenderer`](#class-dataclassrenderer) (2 methods), [`ModuleRenderer`](#class-modulerenderer) (3 methods)

## Classes

### Class `DataclassRenderer`

**Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/module_generation.py:L18-L60`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/module_generation.py#L18-L60) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 1 test

Rendering definition to write dataclasses that have been created in memory into a
python module.

> **Note:** Fields are not rendered yet.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `type_` | `type` | *(required)* | The dataclass to render. |
| `imports` | `set[str]` | `field(default_factory=set, init=False)` | The imports that need to be added to the module.  They are calculated from the dataclass. |
| `base_classes` | `list[str]` | `field(default_factory=list, init=False)` | The base classes that the dataclass inherits from as list of strings. |

#### `DataclassRenderer.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/module_generation.py:L43-L47`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/module_generation.py#L43-L47) (5 LOC)

```python
def __post_init__(self)
```

**Explanation:** Collects the base classes of `type_` and the imports they need.

**Implementation Details:**
- Key calls: `self._initialized_base_classes`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `DataclassRenderer._initialized_base_classes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/module_generation.py:L49-L60`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/module_generation.py#L49-L60) (12 LOC)

```python
def _initialized_base_classes(self)
```

**Explanation:** Adds each base of `type_` to `base_classes`, by name for a class
created in memory and by qualified name otherwise, importing the latter's
module.

**Implementation Details:**
- Key calls: `is_dynamic_class`, `self.base_classes.append`, `module_and_class_name`, `self.imports.add`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-code-generation/src/krrood/code_generation/module_generation.py:47 (DataclassRenderer.__post_init__)`

### Class `ModuleRenderer`

**Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/module_generation.py:L64-L122`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/module_generation.py#L64-L122) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 2 test

Rendering definition to write dataclasses that have been created in memory into a
python module.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `classes` | `list[DataclassRenderer]` | `field(default_factory=list)` | Classes that should be rendered. |
| `imports` | `set[str]` | `field(default_factory=set)` | Imports collected from all classes. |

#### `ModuleRenderer._update_imports`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/module_generation.py:L80-L85`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/module_generation.py#L80-L85) (6 LOC)

```python
def _update_imports(self)
```

**Explanation:** Adds the imports of every class in `classes` to `imports`.

**Implementation Details:**
- Key calls: `self.imports.update`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-code-generation/src/krrood/code_generation/module_generation.py:95 (ModuleRenderer.from_dataclasses)`

#### `ModuleRenderer.from_dataclasses`

- **Kind:** `classmethod` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/module_generation.py:L88-L96`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/module_generation.py#L88-L96) (9 LOC)

```python
@classmethod
def from_dataclasses(cls, *, classes: list[type])
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `classes`: `list[type]` — The dataclasses to render.

**Returns:** A renderer of a module holding the classes, with the imports they need.

**Implementation Details:**
- Key calls: `result._update_imports`, `cls`, `DataclassRenderer`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/krrood_test/test_code_generation/test_module_generation.py:29 (test_module_generation)`

#### `ModuleRenderer.write_to_file`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/module_generation.py:L98-L122`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/module_generation.py#L98-L122) (25 LOC)

```python
def write_to_file(self, *, path: Path)
```

**Explanation:** Renders the collected `DataclassRenderer` definitions and aggregated `imports` into Python source using a `jinja2.Environment` loading `templates/python_module.py.jinja`, writes the output to `path`, and formats the resulting file in place with `run_black_on_file`. Currently exercised in tests (`TEST_ONLY`) for serializing dynamically built dataclass hierarchies to disk.

**Contract (Docstring):** Write the module to a file.

**Parameters:**
- `path`: `Path` — The path to write the module to.

**Implementation Details:**
- Key calls: `run_black_on_file`, `str`, `open`, `file.write`, `template.render`, `env.get_template`, `jinja2.Environment`, `jinja2.FileSystemLoader`, `os.path.join`, `os.path.dirname`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/krrood_test/test_code_generation/test_module_generation.py:35 (test_module_generation)`
