[Master Index](../../README.md) / [KRROOD](../README.md)

# `krrood-code-generation` — AST Emission, Jinja2 Rendering & Formatting Utilities

## 1. Overview & Role in CRAM

`krrood-code-generation` (`krrood.code_generation`) provides the **shared Python source-generation, AST-emission, import-management, identifier-normalization, and formatter-integration toolkit** used across the `krrood` ecosystem. Built solely on `krrood-core`, `jinja2`, and `inflection`, it decouples template rendering and source synthesis from domain-specific generators so that **5 sibling `krrood-*` distributions** (`krrood-eql`, `krrood-rdr`, `krrood-ormatic`, `krrood-ontomatic`, and `krrood-development-tools` — **14 production files**) share one canonical implementation instead of duplicating AST builders, type-hint stringifiers, and import deduplicators.

Key generation pipelines backed by `krrood-code-generation`:
- **Automatic SQLAlchemy ORM Generation (`krrood-ormatic`)**: Uses `CodeGenerator`, `extract_types`, and `run_ruff_format_on_file` to emit and format `ormatic_interface.py` across 7 CRAM packages.
- **EQL Rule & Corner-Case Serialization (`krrood-eql`)**: Uses `SourceEmitter` / `ValueSourceEmitter`, `ast_helpers`, `DataclassConstructorSerializer`, `CodeGenerator`, `get_imports_from_types`, `render_dict_literal`, `value_to_source`, and `remove_unused_imports` to serialize EQL queries, RDR corner cases, and generated test-result modules.
- **Ripple-Down Rules (`krrood-rdr`)**: Uses `get_imports_from_types`, `stringify_type_hint`, and `naming` helpers to emit user-editable rule modules and templates.
- **OWL Ontology-to-Python Generation (`krrood-ontomatic`)**: Uses `to_camel_case` and `to_snake_case` to translate OWL IRIs into valid Python class and field names.
- **Agent Instructions & Issue Forms (`krrood-development-tools`)**: Uses `CodeGenerator` to render `AGENTS.md`, `SKILL.md`, and `.github/ISSUE_TEMPLATE/*.yml`.

## 2. Architecture & Subsystems

`krrood-code-generation` consists of **15 Python files** (**1,463 LOC**, **26 classes**, **64 callables**) organized into six cohesive layers:

1. **Jinja2 Rendering Core (`generator.py`)**:
   - `CodeGenerator(template_directory)` initializes a `jinja2.Environment` with `FileSystemLoader`, `trim_blocks=True`, and `lstrip_blocks=True`, exposing `render(template_name, **context)` for deterministic whitespace-clean output across Python, Markdown, and YAML templates.
2. **Specificity-Ranked AST Source Emission (`source_emission.py`, `ast_helpers.py`, `dataclass_source.py`)**:
   - `ast_helpers.py` provides readable `ast.*` constructors (`ast_load_name`, `ast_attribute_access`, `ast_enum_member`, `ast_call`, `ast_compare`, `ast_comparison_operator_class`, `ast_with_block`) and location-fixed unparsing (`ast_unparse_expression`, `ast_unparse_statements`).
   - `SourceEmitter[EmittedType]` combines `SubClassSafeGeneric` and `SpecificityRankedAlternative` so each emitter binds the concrete type it handles and `SourceEmitter.emit_for(...)` picks the unique most-specific applicable emitter (raising `NoApplicableSourceEmitterError` if none apply).
   - `ValueSourceEmitter` provides built-in emitters for `None`, `bool`, `int`, `float`, `str` (excluding `Enum` subclasses), `Enum` members, and recursive dataclass constructors while collecting `referenced_types` in `SourceEmissionContext`.
   - `ObjectSourceSerializer` / `DataclassConstructorSerializer` package the rendered expression and its `referenced_types` into an `ObjectSource` result (wrapping failures in `ObjectNotSerializableError`).
3. **Type-Hint & Value Stringification (`object_to_source.py`, `imports.py`, `naming.py`, `enums.py`)**:
   - `object_to_source.py` converts live Python objects and annotations into code strings (`extract_types`, `stringify_type_hint`, `value_to_source`, `render_dict_literal`, `get_types_to_import_from_type_hints`, `get_types_to_import_from_function_type_hints`).
   - `imports.py` validates callable annotations (`validate_annotations` ignoring `PythonBuiltinParameterNames.SELF`/`CLS`), generates callable imports (`ImportData`, `generate_import_statement_for_callable`), and groups/deduplicates type imports (`get_type_names_per_module_from_types`, `get_imports_from_types`) — remapping `typing` to `typing_extensions`, emitting stem aliases for nested classes (`Inner = Outer.Inner`), and optionally converting intra-package imports to relative paths.
   - `naming.py` wraps `inflection` (`to_snake_case`, `to_camel_case`, `camel_case_to_lower_camel_case`).
4. **External Formatter Integration (`formatting.py`)**:
   - Subprocess wrappers `run_black_on_file`, `run_ruff_check_fix_on_file`, `run_ruff_format_on_file`, and stdin-piped `remove_unused_imports` (`ruff check --isolated --select F401 --fix`) normalize failures into `krrood.exceptions.SubprocessExecutionError`.
5. **High-Level Dataclass & Function-Case Synthesis (`module_generation.py`, `function_case.py`, `templates/`)**:
   - `DataclassRenderer` and `ModuleRenderer` render dynamically created in-memory dataclasses into standalone Python modules via `python_module.py.jinja` and format them with Black.
   - `FunctionCase`, `FunctionParameter`, `FunctionMetaData`, and `FunctionCaseGenerator` reflect on a fully annotated callable to emit a typed `@dataclass` subclass capturing its inputs and `_output` return value via `function_case.py.jinja`.
6. **Structured Exceptions (`exceptions.py`)**:
   - `FunctionMissingAnnotationsError`, `ObjectNotSerializableError`, and `NoApplicableSourceEmitterError` (`DataclassException` subclasses).

```mermaid
flowchart TB
    subgraph Core["Template & Formatting Layer"]
        GEN["CodeGenerator (Jinja2 FileSystemLoader)"]
        FMT["formatting.py (ruff format, ruff check --fix, F401 strip, black)"]
    end

    subgraph ASTLayer["AST & Value Emission"]
        ASTH["ast_helpers.py (ast_call, ast_compare, ast_unparse_*)"]
        EMIT["source_emission.py (SourceEmitter[T], ValueSourceEmitter family)"]
        DCS["dataclass_source.py (ObjectSourceSerializer, DataclassConstructorSerializer)"]
        EMIT --> ASTH
        DCS --> EMIT
    end

    subgraph TypesImports["Type Hints, Imports & Naming"]
        O2S["object_to_source.py (extract_types, stringify_type_hint, value_to_source)"]
        IMP["imports.py (get_imports_from_types, generate_import_statement_for_callable)"]
        NAM["naming.py (to_snake_case, to_camel_case)"]
        IMP --> O2S
    end

    subgraph HighLevel["Module & Case Generators"]
        MOD["module_generation.py (ModuleRenderer, DataclassRenderer)"]
        FC["function_case.py (FunctionCaseGenerator, FunctionMetaData)"]
        MOD --> GEN
        MOD --> FMT
        FC --> GEN
        FC --> IMP
    end

    subgraph Consumers["Active krrood Consumers (14 Prod Files)"]
        EQL["krrood-eql (source_emission, rdr/serialization, corner_case, testing)"]
        RDR["krrood-rdr (rdr, rules, template_file_creator)"]
        ORM["krrood-ormatic (sqlalchemy_generator, ormatic)"]
        ONTO["krrood-ontomatic (extraction, ontology_info)"]
        DEV["krrood-development-tools (AGENTS.md, SKILL.md, issue forms)"]
    end

    EQL --> EMIT
    EQL --> DCS
    EQL --> GEN
    EQL --> IMP
    EQL --> FMT
    RDR --> IMP
    RDR --> O2S
    RDR --> NAM
    ORM --> GEN
    ORM --> O2S
    ORM --> FMT
    ONTO --> NAM
    DEV --> GEN
```

## 3. What Is Currently Used (Active Execution Paths & Workflows)

### Usage Breakdown (`manifest.json` & `repo_index.json`)

Because `krrood-code-generation` is consumed exclusively by sibling `krrood-*` distributions (all within the `krrood` top-level package), static call analysis classifies its active call sites as `ACTIVE_INTRA_PACKAGE` (**46** callables, **10** `ACTIVE_POLYMORPHIC_OVERRIDE`, **2** `ACTIVE_FRAMEWORK_HOOK` — **58/64 active**):
- **0** `ACTIVE_CROSS_PACKAGE` (outside `krrood` — higher-level CRAM packages invoke `krrood-ormatic`, `krrood-eql`, or `krrood-development-tools`, which delegate to `krrood-code-generation`)
- **46** `ACTIVE_INTRA_PACKAGE` across **14 importing production files** in 5 sibling `krrood-*` distributions
- **10** `ACTIVE_POLYMORPHIC_OVERRIDE` (`SourceEmitter` concrete subclasses and exception hooks)
- **2** `ACTIVE_FRAMEWORK_HOOK` (`CodeGenerator.__post_init__`, `DataclassRenderer.__post_init__`)
- **3** `TEST_ONLY`
- **2** `UNREFERENCED` + **1** `FRAMEWORK_HOOK_INACTIVE_CLASS`

### Sibling Distribution Consumer Map

| Consuming `krrood-*` Distribution | Prod Files | APIs Consumed | Active Workflow |
|---|---:|---|---|
| `krrood-eql` | 4 | `SourceEmitter`, `ValueSourceEmitter`, `ast_helpers`, `DataclassConstructorSerializer`, `CodeGenerator`, `get_imports_from_types`, `value_to_source`, `render_dict_literal`, `remove_unused_imports`, `camel_case_to_lower_camel_case` | EQL query source emission, RDR rule/corner-case serialization, and test-result module generation |
| `krrood-rdr` | 4 | `get_imports_from_types`, `stringify_type_hint`, `naming` re-exports | Generating and updating Ripple-Down Rules Python modules and user templates |
| `krrood-ormatic` | 2 | `CodeGenerator`, `extract_types`, `run_ruff_format_on_file` | Generating and formatting SQLAlchemy `ormatic_interface.py` files across CRAM |
| `krrood-ontomatic` | 2 | `to_camel_case`, `to_snake_case` | Mapping OWL ontology classes/properties to Python dataclass identifiers |
| `krrood-development-tools` | 2 | `CodeGenerator` | Rendering `AGENTS.md`, `.claude/skills/*/SKILL.md`, and `.github/ISSUE_TEMPLATE/*.yml` |

### Test-Only, Inactive Hook & Unreferenced Summary

- **Test-Only (3)**:
  - `FunctionCaseGenerator.generate` (9 test hits) — synthesizes `@dataclass` `FunctionCase` subclasses from annotated callables in unit tests (not yet wired into a production CLI or RDR entry point).
  - `ModuleRenderer.from_dataclasses` and `ModuleRenderer.write_to_file` (1 test hit each) — materializes dynamic in-memory dataclasses to Black-formatted `.py` files in tests.
- **Framework Hook on Inactive Class (1)** & **Unreferenced (2)**:
  - `FunctionCaseGenerator.__post_init__` (inactive because `FunctionCaseGenerator` is currently test-only).
  - `FunctionMetaData.string_return_type_hint` and `FunctionParameter.string_type_hint` — properties evaluated inside the Jinja2 template `function_case.py.jinja` rather than Python code, so static Python AST analysis marks them unreferenced even though `FunctionCaseGenerator.generate` renders them via Jinja2.

## 4. Key Classes & Abstractions

| Class / Function | Module | Purpose & Key Details |
|---|---|---|
| `CodeGenerator` | `krrood.code_generation.generator` | Jinja2 `FileSystemLoader` wrapper (`trim_blocks=True`, `lstrip_blocks=True`) backing ORMatic, EQL, and `krrood-development-tools` template emission. |
| `SourceEmitter[EmittedType]` / `ValueSourceEmitter` | `krrood.code_generation.source_emission` | Specificity-ranked AST emitter hierarchy (`SubClassSafeGeneric` + `SpecificityRankedAlternative`) emitting literals, enums, and recursive dataclass constructor calls into `SourceEmissionContext`. |
| `ObjectSourceSerializer` / `DataclassConstructorSerializer` | `krrood.code_generation.dataclass_source` | Pluggable serialization strategy turning dataclass instances into eval-able `ObjectSource(source, referenced_types)`. |
| `ast_load_name` / `ast_call` / `ast_compare` / `ast_unparse_expression` | `krrood.code_generation.ast_helpers` | Concise builders and location-fixed unparsers for generating clean Python AST expressions and statements. |
| `get_imports_from_types` / `generate_import_statement_for_callable` | `krrood.code_generation.imports` | Deduplicated, sorted import-line generator with `typing` -> `typing_extensions` normalization, nested-class stem aliases, and relative-import rewriting. |
| `extract_types` / `stringify_type_hint` / `value_to_source` / `render_dict_literal` | `krrood.code_generation.object_to_source` | Canonical conversion of live Python type annotations, values, and dicts into valid source snippets. |
| `run_ruff_format_on_file` / `remove_unused_imports` / `run_black_on_file` | `krrood.code_generation.formatting` | Subprocess wrappers for Ruff and Black with structured `SubprocessExecutionError` reporting. |
| `ModuleRenderer` / `DataclassRenderer` | `krrood.code_generation.module_generation` | Materializes in-memory or dynamic dataclasses into formatted Python modules via `python_module.py.jinja`. |
| `FunctionCaseGenerator` / `FunctionCase` / `FunctionMetaData` | `krrood.code_generation.function_case` | Reflects on annotated callables to synthesize typed `FunctionCase` dataclass definitions via `function_case.py.jinja`. |

<!-- BEGIN_MODULE_INDEX -->
## Complete Module Index

This package directory covers **15 Python files** and **64 functions/methods** (58 active, 3 test-only, 3 unreferenced).

| Module | Source | Classes | Callables | Active | Test-Only | Unref | Summary |
|---|---|---:|---:|---:|---:|---:|---|
| `krrood.code_generation` *(exports/metadata only)* | [`__init__.py`](../../../../krrood/krrood-code-generation/src/krrood/code_generation/__init__.py) | 0 | 0 | 0 | 0 | 0 | Code generation utilities for the CRAM krrood package. |
| `krrood.code_generation._version` *(exports/metadata only)* | [`_version.py`](../../../../krrood/krrood-code-generation/src/krrood/code_generation/_version.py) | 0 | 0 | 0 | 0 | 0 | Generated package version constant. |
| [`krrood.code_generation.ast_helpers`](modules/krrood/code_generation/ast_helpers.md) | [`ast_helpers.py`](../../../../krrood/krrood-code-generation/src/krrood/code_generation/ast_helpers.py) | 0 | 9 | 9 | 0 | 0 | Provides concise helper builders (`ast_load_name`, `ast_attribute_access`, `ast_enum_member`, `ast_call`, `ast_compare`, `ast_c... |
| [`krrood.code_generation.dataclass_source`](modules/krrood/code_generation/dataclass_source.md) | [`dataclass_source.py`](../../../../krrood/krrood-code-generation/src/krrood/code_generation/dataclass_source.py) | 3 | 3 | 3 | 0 | 0 | Defines the pluggable strategy interface `ObjectSourceSerializer`, its result container `ObjectSource` (`source` string plus `r... |
| [`krrood.code_generation.enums`](modules/krrood/code_generation/enums.md) | [`enums.py`](../../../../krrood/krrood-code-generation/src/krrood/code_generation/enums.py) | 1 | 0 | 0 | 0 | 0 | Defines the `PythonBuiltinParameterNames` `StrEnum` containing `SELF` (`"self"`) and `CLS` (`"cls"`). Referenced by `imports.va... |
| [`krrood.code_generation.exceptions`](modules/krrood/code_generation/exceptions.md) | [`exceptions.py`](../../../../krrood/krrood-code-generation/src/krrood/code_generation/exceptions.py) | 3 | 6 | 6 | 0 | 0 | Declares structured `DataclassException` subclasses for `krrood-code-generation`: `FunctionMissingAnnotationsError` (missing pa... |
| [`krrood.code_generation.formatting`](modules/krrood/code_generation/formatting.md) | [`formatting.py`](../../../../krrood/krrood-code-generation/src/krrood/code_generation/formatting.py) | 0 | 5 | 5 | 0 | 0 | Wraps external source formatters and linters (`black`, `ruff check --fix`, `ruff format`, and stdin-based unused-import strippi... |
| [`krrood.code_generation.function_case`](modules/krrood/code_generation/function_case.md) | [`function_case.py`](../../../../krrood/krrood-code-generation/src/krrood/code_generation/function_case.py) | 4 | 5 | 1 | 1 | 3 | Implements `FunctionCase`, `FunctionParameter`, `FunctionMetaData`, and `FunctionCaseGenerator`, which reflect on a fully annot... |
| [`krrood.code_generation.generator`](modules/krrood/code_generation/generator.md) | [`generator.py`](../../../../krrood/krrood-code-generation/src/krrood/code_generation/generator.py) | 1 | 2 | 2 | 0 | 0 | Provides the `CodeGenerator` dataclass wrapping a `jinja2.Environment` configured with `FileSystemLoader`, `trim_blocks=True`, ... |
| [`krrood.code_generation.imports`](modules/krrood/code_generation/imports.md) | [`imports.py`](../../../../krrood/krrood-code-generation/src/krrood/code_generation/imports.py) | 1 | 4 | 4 | 0 | 0 | Provides callable annotation validation (`validate_annotations`), callable import discovery (`ImportData` and `generate_import_... |
| [`krrood.code_generation.module_generation`](modules/krrood/code_generation/module_generation.md) | [`module_generation.py`](../../../../krrood/krrood-code-generation/src/krrood/code_generation/module_generation.py) | 2 | 5 | 3 | 2 | 0 | Implements `DataclassRenderer` and `ModuleRenderer` to materialize dynamically created or in-memory dataclasses into a Python m... |
| [`krrood.code_generation.naming`](modules/krrood/code_generation/naming.md) | [`naming.py`](../../../../krrood/krrood-code-generation/src/krrood/code_generation/naming.py) | 0 | 3 | 3 | 0 | 0 | Thin wrapper around `inflection` exposing `to_snake_case`, `to_camel_case`, and `camel_case_to_lower_camel_case` (with empty-st... |
| [`krrood.code_generation.object_to_source`](modules/krrood/code_generation/object_to_source.md) | [`object_to_source.py`](../../../../krrood/krrood-code-generation/src/krrood/code_generation/object_to_source.py) | 0 | 6 | 6 | 0 | 0 | Canonical conversion helpers turning live Python type hints, values, and dictionary items into Python source-code strings (`ext... |
| [`krrood.code_generation.source_emission`](modules/krrood/code_generation/source_emission.md) | [`source_emission.py`](../../../../krrood/krrood-code-generation/src/krrood/code_generation/source_emission.py) | 11 | 16 | 16 | 0 | 0 | Defines an extensible specificity-ranked AST emitter hierarchy rooted at `SourceEmitter[EmittedType]` (combining `SubClassSafeG... |
| `krrood.code_generation.templates` *(exports/metadata only)* | [`__init__.py`](../../../../krrood/krrood-code-generation/src/krrood/code_generation/templates/__init__.py) | 0 | 0 | 0 | 0 | 0 | Template package for code-generation Jinja2 templates. |
<!-- END_MODULE_INDEX -->
