[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../../README.md)

# Module `krrood.entity_query_language.verbalization.rendering.source_documentation`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/source_documentation.py`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/source_documentation.py) (95 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 0 classes, 5 top-level functions, 5 total functions/methods (5 active, 0 test-only, 0 unreferenced)

## Overview

Extracts concise one-line class and PEP 257 attribute docstrings (`first_docstring_line`, `_attribute_docstrings`, `docstring_for_source_ref`) via AST parsing to populate hover documentation tooltips in HTML verbalization outputs.

## Contents

- **Top-Level Functions:** [`first_docstring_line`](#first_docstring_line), [`_annotated_target_name`](#_annotated_target_name), [`_string_expression_first_line`](#_string_expression_first_line), [`_attribute_docstrings`](#_attribute_docstrings), [`docstring_for_source_ref`](#docstring_for_source_ref)

## Top-Level Functions

### `first_docstring_line`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/source_documentation.py:L15-L26`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/source_documentation.py#L15-L26) (12 LOC)

```python
def first_docstring_line(documented_object: Any) -> str | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `documented_object`: `Any`

**Returns:** `str | None` — The first non-empty line of *documented_object*'s docstring, or `None`.

**Implementation Details:**
- Key calls: `docstring.splitlines`, `line.strip`, `inspect.getdoc`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/source_documentation.py:90 (docstring_for_source_ref)`

### `_annotated_target_name`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/source_documentation.py:L29-L33`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/source_documentation.py#L29-L33) (5 LOC)

```python
def _annotated_target_name(node: ast.AST) -> str | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `ast.AST`

**Returns:** `str | None` — The target name when *node* is an annotated assignment with a simple name target.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/source_documentation.py:70 (_attribute_docstrings)`

### `_string_expression_first_line`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/source_documentation.py:L36-L49`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/source_documentation.py#L36-L49) (14 LOC)

```python
def _string_expression_first_line(node: ast.AST) -> str | None
```

**Explanation:** attribute docstring), else `None`.

**Parameters:**
- `node`: `ast.AST`

**Returns:** `str | None` — The first stripped line when *node* is a bare string expression (a PEP 257

**Implementation Details:**
- Key calls: `node.value.value.splitlines`, `line.strip`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/source_documentation.py:73 (_attribute_docstrings)`

### `_attribute_docstrings`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/source_documentation.py:L53-L77`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/source_documentation.py#L53-L77) (25 LOC)

```python
@weak_key_cache
def _attribute_docstrings(cls: type) -> dict[str, str]
```

**Explanation:** Parses a class's Python source via `inspect.getsource`, `textwrap.dedent`, and `ast.parse` to extract PEP 257 attribute docstrings (string literal statements immediately following annotated class-body fields). Returns `{field_name: first_docstring_line}` for hover tooltips in rendered HTML/documentation output, gracefully returning `{}` when source inspection fails (e.g., C extensions).

**Returns:** `dict[str, str]` — A mapping of field name to its first PEP 257 attribute docstring line, or an empty mapping when the source is unavailable (e.g. C-extension classes).

**Implementation Details:**
- Key calls: `zip`, `_annotated_target_name`, `_string_expression_first_line`, `getattr`, `ast.parse`, `textwrap.dedent`, `inspect.getsource`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/source_documentation.py:92 (docstring_for_source_ref)`

### `docstring_for_source_ref`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/source_documentation.py:L80-L95`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/source_documentation.py#L80-L95) (16 LOC)

```python
def docstring_for_source_ref(source_reference: SourceReference) -> str | None
```

**Explanation:** Attribute documentation follows the project convention of a bare string expression
immediately below the field definition (a PEP 257 attribute docstring).

**Parameters:**
- `source_reference`: `SourceReference` — The source reference to document.

**Returns:** `str | None` — The first docstring line for the class or field *source_reference* points at, or `None` when no documentation is found.

**Implementation Details:**
- Key calls: `_attribute_docstrings(clazz).get`, `_attribute_docstrings`, `first_docstring_line`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/renderer.py:75 (FragmentRenderer._render_role)`
