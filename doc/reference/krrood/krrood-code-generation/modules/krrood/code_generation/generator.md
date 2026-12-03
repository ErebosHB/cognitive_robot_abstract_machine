[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-code-generation`)](../../../README.md)

# Module `krrood.code_generation.generator`

- **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/generator.py`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/generator.py) (60 lines)
- **Package / Subpackage:** `krrood/krrood-code-generation`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Provides the `CodeGenerator` dataclass wrapping a `jinja2.Environment` configured with `FileSystemLoader`, `trim_blocks=True`, and `lstrip_blocks=True` for a given `template_directory`. Serves as the shared template-rendering base across `krrood-code-generation` and downstream generators such as `krrood-ormatic` and `krrood-rdr`.

> **Module docstring:** Base class for Jinja2-based Python code generation.

## Contents

- **Classes:** [`CodeGenerator`](#class-codegenerator) (2 methods)

## Classes

### Class `CodeGenerator`

**Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/generator.py:L13-L60`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/generator.py#L13-L60) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 16 prod, 5 test

Base class for Jinja2-based code generation.

Each domain package that needs Jinja2 templates instantiates this class
with its own *template_directory* so templates live alongside the code that
uses them.

.. code-block:: python

    from importlib.resources import files

    generator = CodeGenerator(
        template_directory=str(files("my.package") / "templates")
    )
    output = generator.render("my_template.py.jinja", variable=...)

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `template_directory` | `str` | *(required)* | Absolute path to the templates directory. |
| `environment` | `jinja2.Environment` | `field(init=False, default=None)` | The Jinja2 `jinja2.Environment` used to load and render templates. |

#### `CodeGenerator.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/generator.py:L43-L48`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/generator.py#L43-L48) (6 LOC)

```python
def __post_init__(self)
```

**Explanation:** Initializes `self.environment` with a `jinja2.Environment` backed by `jinja2.FileSystemLoader(self.template_directory)` with both `trim_blocks=True` and `lstrip_blocks=True`. This keeps generated Python indentation clean by stripping trailing newlines and leading whitespace around Jinja block tags.

**Implementation Details:**
- Mutates state: `self.environment`
- Key calls: `jinja2.Environment`, `jinja2.FileSystemLoader`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `CodeGenerator.render`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/generator.py:L50-L60`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/generator.py#L50-L60) (11 LOC)

```python
def render(self, *, template_name: str, **context: object) -> str
```

**Explanation:** Load *template_name* and render it with *context*.

**Parameters:**
- `template_name`: `str` — The `.py.jinja` file name (e.g. `"rdr_module.py.jinja"`).
- `**context`: `object` — Keyword arguments passed to the template as variables.

**Returns:** `str` — The rendered source string.

**Implementation Details:**
- Key calls: `template.render`, `self.environment.get_template`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (7 sites) (cross-pkg: 0, intra-pkg: 7, dynamic: 0, tests: 3)
- Intra-package callers: `krrood/krrood-code-generation/src/krrood/code_generation/function_case.py:176 (FunctionCaseGenerator.generate)`, `krrood/krrood-development-tools/src/krrood/development_tools/agents/instructions.py:93 (AgentsInstructions.text)`, `krrood/krrood-development-tools/src/krrood/development_tools/agents/instructions.py:127 (SkillInstructions.text)`, `krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form_files.py:72 (IssueFormFile.text)`, `krrood/krrood-eql/src/krrood/entity_query_language/rdr/serialization.py:241 (RippleDownRulesSerializer.to_source)`, `krrood/krrood-eql/src/krrood/entity_query_language/testing/result_generation.py:143 (VerbalizationResultGenerator.generate)` (+1 more)
- Test references: `test/krrood_test/test_code_generation/test_generator.py:39 (TestCodeGenerator.test_render_template)`, `test/krrood_test/test_code_generation/test_generator.py:58 (TestCodeGenerator.test_render_empty_template)`, `test/krrood_test/test_code_generation/test_generator.py:70 (TestCodeGenerator.test_template_not_found)`
