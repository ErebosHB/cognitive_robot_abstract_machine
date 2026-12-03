[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-code-generation`)](../../../README.md)

# Module `krrood.code_generation.function_case`

- **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/function_case.py`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/function_case.py) (187 lines)
- **Package / Subpackage:** `krrood/krrood-code-generation`
- **Definitions:** 4 classes, 0 top-level functions, 5 total functions/methods (1 active, 1 test-only, 3 unreferenced)

## Overview

Implements `FunctionCase`, `FunctionParameter`, `FunctionMetaData`, and `FunctionCaseGenerator`, which reflect on a fully annotated Python callable to emit a Jinja2-rendered `@dataclass` subclass of `FunctionCase` (mirroring parameters as fields and the return type as `_output`). Used in Ripple-Down Rules (RDR) / test workflows to turn functions into typed case dataclasses.

## Contents

- **Classes:** [`FunctionCase`](#class-functioncase) (0 methods), [`FunctionParameter`](#class-functionparameter) (1 methods), [`FunctionMetaData`](#class-functionmetadata) (2 methods), [`FunctionCaseGenerator`](#class-functioncasegenerator) (2 methods)

## Classes

### Class `FunctionCase`

**Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/function_case.py:L27-L40`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/function_case.py#L27-L40) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

Base class for function cases (dataclass representations of a function).

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `function` | `ClassVar[Callable]` | *(required)* | The original (unwrapped) function object. |
| `_output` | `Any` | `field(init=False)` | The output of the function. The return type should be specified in the subclass. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `FunctionParameter`

**Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/function_case.py:L44-L63`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/function_case.py#L44-L63) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

A single parameter of a function.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `str` | *(required)* | The name of the parameter. |
| `type_hint` | `Any` | *(required)* | The type hint of the parameter. |

#### `FunctionParameter.string_type_hint`

- **Kind:** `cached_property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/function_case.py:L59-L63`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/function_case.py#L59-L63) (5 LOC)

```python
@cached_property
def string_type_hint(self) -> str
```

**Explanation:** Cached property returning `stringify_type_hint(self.type_hint)`.

**Returns:** `str` — The string representation of the type hint.

**Implementation Details:**
- Key calls: `stringify_type_hint`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `FunctionMetaData`

**Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/function_case.py:L67-L110`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/function_case.py#L67-L110) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

Metadata about a function.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `parameter_data` | `list[FunctionParameter]` | `field(default_factory=list)` | The data of the parameters of the function. |
| `return_type_hint` | `Any` | `None` | The return type hint of the function. |

#### `FunctionMetaData.from_function`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/function_case.py:L82-L103`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/function_case.py#L82-L103) (22 LOC)

```python
@classmethod
def from_function(cls, *, function: Callable) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `function`: `Callable` — The function to extract metadata from.

**Returns:** `Self` — A FunctionMetaData instance containing the given function's metadata.

**Implementation Details:**
- Key calls: `cls`, `type_hints.get`, `FunctionParameter`, `signature.parameters.items`, `inspect.signature`, `get_type_hints_of_object`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-code-generation/src/krrood/code_generation/function_case.py:168 (FunctionCaseGenerator.generate)`

#### `FunctionMetaData.string_return_type_hint`

- **Kind:** `cached_property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/function_case.py:L106-L110`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/function_case.py#L106-L110) (5 LOC)

```python
@cached_property
def string_return_type_hint(self) -> str
```

**Explanation:** Cached property returning `stringify_type_hint(self.return_type_hint)`.

**Returns:** `str` — The string representation of the return type hint.

**Implementation Details:**
- Key calls: `stringify_type_hint`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `FunctionCaseGenerator`

**Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/function_case.py:L114-L187`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/function_case.py#L114-L187) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 10 test

Generates a dataclass FunctionCase subclass source for a given function.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `base_class` | `type[FunctionCase]` | `FunctionCase` | The base class to inherit from.  Must be a subclass of `FunctionCase`. |
| `code_generator` | `CodeGenerator` | `field(init=False)` | Jinja code generator bound to this package's templates directory. |
| `template_file_name` | `ClassVar[str]` | `'function_case.py.jinja'` | The name of the template file to use for generating FunctionCase subclasses. |

#### `FunctionCaseGenerator.__post_init__`

- **Kind:** `dunder` | **Usage:** ⚫ Inactive Hook (Unreferenced Class) | **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/function_case.py:L134-L136`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/function_case.py#L134-L136) (3 LOC)

```python
def __post_init__(self)
```

**Explanation:** Dataclass post-initialization hook that locates the packaged `krrood.code_generation.templates` directory using `importlib.resources.files` and binds `self.code_generator` to a `CodeGenerator` configured for that template path. Ensures `generate()` can always resolve `function_case.py.jinja` regardless of the caller's working directory.

**Implementation Details:**
- Mutates state: `self.code_generator`
- Key calls: `CodeGenerator`, `str`, `importlib.resources.files`

**Usage & Call Sites:**
- Status: **⚫ Inactive Hook (Unreferenced Class)** — Protocol/framework hook on a class with no static production references (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `FunctionCaseGenerator.generate`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/function_case.py:L138-L187`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/function_case.py#L138-L187) (50 LOC)

```python
def generate(self, *, function: Callable, class_name: str | None=None) -> str
```

**Explanation:** Generates Python source code for a `@dataclass` subclass of `self.base_class` (defaulting to `FunctionCase`) representing a target `function`. It validates that all non-receiver parameters and the return value are annotated via `validate_annotations`, derives a CamelCase `class_name` when omitted, collects callable and type-hint import lines (`generate_import_statement_for_callable`, `get_types_to_import_from_function_type_hints`, `get_imports_from_types`), extracts `FunctionMetaData`, and renders `function_case.py.jinja`. Currently exercised in tests (`TEST_ONLY`) to synthesize typed case classes for function-based rule modeling.

**Contract (Docstring):** Generate Python source for a `@dataclass` subclass of `FunctionCase`.

The generated class has:

- `function: ClassVar[Callable] = <access_expression>` — bound to the
  decorated callable via a module-level import (wrapped in try/except so
  the source can also be executed in isolated test namespaces).
- One field per annotated parameter (`self` / `cls` excluded).
- `_output: <return_annotation>` — the attribute the RDR will predict.

**Parameters:**
- `function`: `Callable` — The callable to generate a case type for.
- `class_name`: `str | None` = `None` — Override for the generated class name.  When `None` the name is derived from `function.__name__` via `to_camel_case`.

**Returns:** `str` — A Python source string that can be written to a `.py` file.

**Implementation Details:**
- Key calls: `self.code_generator.render`, `FunctionMetaData.from_function`, `get_imports_from_types`, `list`, `get_types_to_import_from_function_type_hints`, `generate_import_statement_for_callable`, `to_camel_case`, `validate_annotations`
- Raises: `FunctionMissingAnnotationsError` (If any required annotation is absent.)

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (9 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 9)
- Test references: `test/krrood_test/test_code_generation/test_function_case.py:53 (distance_source)`, `test/krrood_test/test_code_generation/test_function_case.py:66 (TestValidateAnnotationsMissingParameter.test_raises_on_unannotated_positional_parameter)`, `test/krrood_test/test_code_generation/test_function_case.py:73 (TestValidateAnnotationsMissingParameter.test_raises_when_all_parameters_lack_annotations)`, `test/krrood_test/test_code_generation/test_function_case.py:86 (TestValidateAnnotationsMissingReturn.test_raises_on_missing_return_annotation)`, `test/krrood_test/test_code_generation/test_function_case.py:99 (TestValidateAnnotationsSelfExcluded.test_self_without_annotation_does_not_raise)` (+4 more)
