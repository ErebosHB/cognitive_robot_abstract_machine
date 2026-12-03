[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-code-generation`)](../../../README.md)

# Module `krrood.code_generation.formatting`

- **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/formatting.py`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/formatting.py) (89 lines)
- **Package / Subpackage:** `krrood/krrood-code-generation`
- **Definitions:** 0 classes, 5 top-level functions, 5 total functions/methods (5 active, 0 test-only, 0 unreferenced)

## Overview

Wraps external source formatters and linters (`black`, `ruff check --fix`, `ruff format`, and stdin-based unused-import stripping via `ruff check --isolated --select F401 --fix`) behind subprocess helpers that normalize failures into `krrood.exceptions.SubprocessExecutionError`.

> **Module docstring:** Source-code formatting helpers backed by external tools (Black, Ruff).

## Contents

- **Top-Level Functions:** [`run_subprocess_on_file`](#run_subprocess_on_file), [`run_black_on_file`](#run_black_on_file), [`run_ruff_check_on_file`](#run_ruff_check_on_file), [`run_ruff_format_on_file`](#run_ruff_format_on_file), [`remove_unused_imports`](#remove_unused_imports)

## Top-Level Functions

### `run_subprocess_on_file`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/formatting.py:L16-L28`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/formatting.py#L16-L28) (13 LOC)

```python
def run_subprocess_on_file(command: list[str]) -> None
```

**Explanation:** Run a subprocess command and handle errors.

**Parameters:**
- `command`: `list[str]` — The command to run as a list of arguments.

**Returns:** `None`

**Implementation Details:**
- Key calls: `subprocess.run`, `SubprocessExecutionError`
- Raises: `SubprocessExecutionError` (If the subprocess command fails.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-code-generation/src/krrood/code_generation/formatting.py:38 (run_black_on_file)`, `krrood/krrood-code-generation/src/krrood/code_generation/formatting.py:48 (run_ruff_check_on_file)`, `krrood/krrood-code-generation/src/krrood/code_generation/formatting.py:58 (run_ruff_format_on_file)`

### `run_black_on_file`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/formatting.py:L31-L38`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/formatting.py#L31-L38) (8 LOC)

```python
def run_black_on_file(filename: str) -> None
```

**Explanation:** Format *filename* with Black.

**Parameters:**
- `filename`: `str` — The name of the file to format.

**Returns:** `None`

**Implementation Details:**
- Key calls: `run_subprocess_on_file`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-code-generation/src/krrood/code_generation/module_generation.py:122 (ModuleRenderer.write_to_file)`

### `run_ruff_check_on_file`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/formatting.py:L41-L48`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/formatting.py#L41-L48) (8 LOC)

```python
def run_ruff_check_on_file(filename: str) -> None
```

**Explanation:** Lint and fix *filename* with Ruff.

**Parameters:**
- `filename`: `str` — The name of the file to format.

**Returns:** `None`

**Implementation Details:**
- Key calls: `run_subprocess_on_file`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/testing/result_generation.py:156 (VerbalizationResultGenerator.write)`

### `run_ruff_format_on_file`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/formatting.py:L51-L58`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/formatting.py#L51-L58) (8 LOC)

```python
def run_ruff_format_on_file(filename: str) -> None
```

**Explanation:** Format *filename* with Ruff.

**Parameters:**
- `filename`: `str` — The name of the file to format.

**Returns:** `None`

**Implementation Details:**
- Key calls: `run_subprocess_on_file`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/testing/result_generation.py:157 (VerbalizationResultGenerator.write)`, `krrood/krrood-ormatic/src/krrood/ormatic/sqlalchemy_generator.py:63 (SQLAlchemyGenerator.to_sqlalchemy_file)`

### `remove_unused_imports`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/formatting.py:L61-L89`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/formatting.py#L61-L89) (29 LOC)

```python
def remove_unused_imports(source: str) -> str
```

**Explanation:** Invokes `python -m ruff check --isolated --select F401 --fix --quiet -` via `subprocess.run`, piping `source` on stdin and returning Ruff's cleaned stdout with unused imports stripped. Raises `SubprocessExecutionError` capturing command, return code, stdout, and stderr if Ruff exits with a non-zero status, ensuring generated Python modules contain only active imports.

**Contract (Docstring):** Remove the imports *source* never uses, as Ruff's unused-import fix does.

**Parameters:**
- `source`: `str` — The Python module source.

**Returns:** `str` — The module source without its unused imports.

**Implementation Details:**
- Key calls: `SubprocessExecutionError`, `subprocess.run`
- Raises: `SubprocessExecutionError` (If Ruff cannot fix the source.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/rdr/serialization.py:240 (RippleDownRulesSerializer.to_source)`
