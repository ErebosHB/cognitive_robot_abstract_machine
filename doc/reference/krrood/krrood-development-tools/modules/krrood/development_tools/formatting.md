[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-development-tools`)](../../../README.md)

# Module `krrood.development_tools.formatting`

- **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/formatting.py`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/formatting.py) (257 lines)
- **Package / Subpackage:** `krrood/krrood-development-tools`
- **Definitions:** 7 classes, 0 top-level functions, 6 total functions/methods (5 active, 0 test-only, 1 unreferenced)

## Overview

Implements `DocstringFormatter`, `Formatter`, and `FileFormattingOutcome` powering `krrood format`: runs isolated `ruff format`, applies `docformatter`, and runs a convergence `ruff format` pass in a temporary directory, keeping docformatter's output only when it remains stable under Ruff.

> **Module docstring:** Formats Python files with ruff, then applies docformatter only where its output stays
stable under a second ruff pass.

docformatter can miscount the blank lines it leaves after an attribute docstring that
immediately precedes a decorated top-level class or function definition (it forgets to
special-case the decorator), so it sometimes undoes exactly what ruff then re-adds. Re-
running both tools forever would never converge for those files, so the plain ruff-
formatted content is kept for a file whenever docformatter's result does not survive a
subsequent ruff pass unchanged.

## Contents

- **Classes:** [`Formatter`](#class-formatter) (1 methods), [`RuffArgument`](#class-ruffargument) (0 methods), [`DocformatterOption`](#class-docformatteroption) (0 methods), [`RuffExitCode`](#class-ruffexitcode) (0 methods), [`DocformatterExitCode`](#class-docformatterexitcode) (0 methods), [`FileFormattingOutcome`](#class-fileformattingoutcome) (1 methods), [`DocstringFormatter`](#class-docstringformatter) (4 methods)

## Classes

### Class `Formatter`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/formatting.py:L35-L59`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/formatting.py#L35-L59) | **Bases:** `StrEnum` | **Class references:** 2 prod, 2 test

The formatting tools, by the module name they run under.

#### `Formatter.run`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/formatting.py:L43-L59`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/formatting.py#L43-L59) (17 LOC)

```python
def run(self, *, arguments: Sequence[str], file_path: Path) -> int
```

**Explanation:** Run this tool on `file_path` with the interpreter running this code.

**Parameters:**
- `arguments`: `Sequence[str]` — The command line arguments to pass before the file.
- `file_path`: `Path` — The file to format, in place.

**Returns:** `int` — The tool's exit code.

**Implementation Details:**
- Key calls: `subprocess.run`, `str`, `importlib.util.find_spec`, `FormatterNotInstalled`
- Raises: `FormatterNotInstalled` (If the tool is not installed for this interpreter.)

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `RuffArgument`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/formatting.py:L62-L80`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/formatting.py#L62-L80) | **Bases:** `StrEnum` | **Class references:** 3 prod, 2 test

The command line arguments ruff is run with.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `DocformatterOption`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/formatting.py:L83-L92`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/formatting.py#L83-L92) | **Bases:** `StrEnum` | **Class references:** 1 prod, 0 test

The command line options docformatter is run with.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `RuffExitCode`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/formatting.py:L95-L100`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/formatting.py#L95-L100) | **Bases:** `IntEnum` | **Class references:** 1 prod, 0 test

The exit code ruff reports when it formatted a file successfully.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `DocformatterExitCode`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/formatting.py:L103-L109`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/formatting.py#L103-L109) | **Bases:** `IntEnum` | **Class references:** 1 prod, 0 test

The exit codes docformatter reports when it formatted a file successfully.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `FileFormattingOutcome`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/formatting.py:L116-L148`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/formatting.py#L116-L148) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

The result of formatting a single file.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `path` | `Path` | *(required)* | The file that was formatted. |
| `original_content` | `str` | *(required)* | The file's content before formatting. |
| `final_content` | `str` | *(required)* | The file's content to write back. |
| `docstrings_reformatted` | `bool` | *(required)* | Whether docformatter's changes were kept.  False means they were discarded because they conflicted with ruff. |

#### `FileFormattingOutcome.changed`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/formatting.py:L144-L148`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/formatting.py#L144-L148) (5 LOC)

```python
@property
def changed(self) -> bool
```

**Explanation:** Whether formatting changed the file's content.

**Returns:** `bool` — Returns `self.final_content != self.original_content`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (13 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 13, tests: 1)
- Polymorphic/dynamic production references: `krrood/krrood-development-tools/src/krrood/development_tools/formatting.py:218 (DocstringFormatter.format_files)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/mode_widget.py:208 (ModeWidget.add_evidence_row)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/posterior_widget.py:241 (PosteriorWidget.add_evidence_row)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/query_widget.py:149 (QueryWidget.add_variable_row)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/query_widget.py:150 (QueryWidget.add_variable_row)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py:187 (NumericIntervalWidget._on_slider_changed)` (+7 more)
- Test references: `test/krrood_probabilistic_models_test/test_gui/test_querypage.py:23 (test_selecting_a_continuous_variable_constrains_it_with_the_slider)`

### Class `DocstringFormatter`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/formatting.py:L152-L257`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/formatting.py#L152-L257) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 6 test

Formats files with ruff, and their docstrings with docformatter where docformatter
agrees with ruff.

#### `DocstringFormatter.format_file`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/formatting.py:L158-L204`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/formatting.py#L158-L204) (47 LOC)

```python
def format_file(self, *, path: Path) -> FileFormattingOutcome
```

**Explanation:** Computes the formatted contents of `path` inside an isolated `tempfile.TemporaryDirectory` without mutating the source file. Runs `ruff format` first (returning unchanged on syntax/ruff failure), then runs `docformatter` and a second `ruff format` pass; keeps docformatter's changes only if the second Ruff pass leaves the file byte-identical, otherwise falls back to `ruff_only_content` to guarantee idempotence.

**Contract (Docstring):** Compute the formatted content of one file without writing it back.

**Parameters:**
- `path`: `Path` — The file to format.

**Returns:** `FileFormattingOutcome` — The formatting outcome for `path`.

**Implementation Details:**
- Key calls: `FileFormattingOutcome`, `tempfile.TemporaryDirectory`, `Path`, `scratch_path.write_text`, `self._run_ruff`, `scratch_path.read_text`, `self._run_docformatter`, `path.read_text`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 5)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/formatting.py:217 (DocstringFormatter.format_files)`
- Test references: `test/krrood_test/test_development_tools/test_docstring_formatting.py:36 (test_formats_code_and_docstrings_when_the_tools_agree)`, `test/krrood_test/test_development_tools/test_docstring_formatting.py:55 (test_keeps_ruff_output_when_docformatter_conflicts_with_ruff)`, `test/krrood_test/test_development_tools/test_docstring_formatting.py:67 (test_leaves_a_file_ruff_rejects_unchanged)`, `test/krrood_test/test_development_tools/test_docstring_formatting.py:79 (test_formatting_a_file_does_not_write_it)`, `test/krrood_test/test_development_tools/test_docstring_formatting.py:94 (test_a_missing_formatting_tool_is_reported)`

#### `DocstringFormatter.format_files`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/formatting.py:L206-L231`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/formatting.py#L206-L231) (26 LOC)

```python
def format_files(self, *, paths: Sequence[Path]) -> bool
```

**Explanation:** Iterates over `paths` with a `tqdm` progress bar, calling `format_file()` on each file, writing back modified files in place, logging an informational message whenever docformatter conflicted with Ruff and was discarded, and returning `True` if at least one file changed.

**Contract (Docstring):** Format each file, writing back changes and reporting discarded docstring
changes.

**Parameters:**
- `paths`: `Sequence[Path]` — The files to format.

**Returns:** `bool` — Whether any file was modified.

**Implementation Details:**
- Key calls: `tqdm`, `self.format_file`, `outcome.path.write_text`, `logger.info`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/command_line.py:204 (CommandLine.format_files)`

#### `DocstringFormatter._run_ruff`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/formatting.py:L234-L244`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/formatting.py#L234-L244) (11 LOC)

```python
@staticmethod
def _run_ruff(*, file_path: Path) -> bool
```

**Explanation:** Format `file_path` with ruff, in place.

**Parameters:**
- `file_path`: `Path` — The file to format.

**Returns:** `bool` — Whether ruff accepted and formatted the file.

**Implementation Details:**
- Key calls: `Formatter.RUFF.run`, `list`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/formatting.py:185 (DocstringFormatter.format_file)`, `krrood/krrood-development-tools/src/krrood/development_tools/formatting.py:171 (DocstringFormatter.format_file)`

#### `DocstringFormatter._run_docformatter`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/formatting.py:L247-L257`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/formatting.py#L247-L257) (11 LOC)

```python
@staticmethod
def _run_docformatter(*, file_path: Path) -> bool
```

**Explanation:** Format `file_path`'s docstrings with docformatter, in place.

**Parameters:**
- `file_path`: `Path` — The file to format.

**Returns:** `bool` — Whether docformatter ran successfully.

**Implementation Details:**
- Key calls: `list`, `Formatter.DOCFORMATTER.run`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/formatting.py:180 (DocstringFormatter.format_file)`
