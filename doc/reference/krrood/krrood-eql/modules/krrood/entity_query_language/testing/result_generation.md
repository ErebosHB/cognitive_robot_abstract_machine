[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../README.md)

# Module `krrood.entity_query_language.testing.result_generation`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/testing/result_generation.py`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/testing/result_generation.py) (177 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 3 classes, 1 top-level functions, 8 total functions/methods (7 active, 1 test-only, 0 unreferenced)

## Overview

Implements automated snapshot code generation (`VerbalizationResultGenerator`, `AtomicFileReplacement`, `regenerate_verbalization_results`) that renders committed `VerbalizationResult` verification modules for any package using `CodeGenerator` templates and atomic file replacement.

> **Module docstring:** Generates a committed `VerbalizationResult` snapshot module from a
`VerbalizationResultsOfPackage`.

Uses `krrood.code_generation.generator.CodeGenerator` so the module is produced
rather than hand-transcribed: call `regenerate_verbalization_results` from a
package's own `conftest.py` at import time, so the committed file is always fresh and a
wording change shows up as an ordinary diff to review before committing.

## Contents

- **Top-Level Functions:** [`regenerate_verbalization_results`](#regenerate_verbalization_results)
- **Classes:** [`PendingWriteDirectoryName`](#class-pendingwritedirectoryname) (0 methods), [`AtomicFileReplacement`](#class-atomicfilereplacement) (1 methods), [`VerbalizationResultGenerator`](#class-verbalizationresultgenerator) (6 methods)

## Top-Level Functions

### `regenerate_verbalization_results`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/testing/result_generation.py:L160-L177`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/testing/result_generation.py#L160-L177) (18 LOC)

```python
def regenerate_verbalization_results(package: ModuleType, destination: str | Path) -> None
```

**Explanation:** Regenerate *package*'s committed `results` snapshot module at *destination*.

The file is replaced as an `AtomicFileReplacement`. Call this from a
package's own `conftest.py` at import time.

**Parameters:**
- `package`: `ModuleType` — The package whose symbolic callables are discovered and rendered.
- `destination`: `str | Path` — The module file to (re)write.

**Returns:** `None`

**Implementation Details:**
- Key calls: `AtomicFileReplacement(destination=destination).temporary_path`, `AtomicFileReplacement`, `generator.write`, `VerbalizationResultGenerator`, `VerbalizationResultsOfPackage`, `Path`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/krrood_test/conftest.py:178 (<module>)`

## Classes

### Class `PendingWriteDirectoryName`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/testing/result_generation.py:L37-L46`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/testing/result_generation.py#L37-L46) | **Bases:** `StrEnum` | **Class references:** 1 prod, 2 test

The names of the directories a file is written to before it replaces its destination.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `AtomicFileReplacement`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/testing/result_generation.py:L50-L74`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/testing/result_generation.py#L50-L74) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 5 test

The replacement of a file by a completely written new version, so that a concurrent
reader, such as a pytest-xdist worker, never observes a partially written file.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `destination` | `Path` | *(required)* | The file to replace. |

#### `AtomicFileReplacement.temporary_path`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/testing/result_generation.py:L62-L74`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/testing/result_generation.py#L62-L74) (13 LOC)

```python
@contextmanager
def temporary_path(self) -> Iterator[Path]
```

**Explanation:** Implementation defined in source.

**Returns:** `Iterator[Path]` — A path to write the new version to, which replaces `destination` once the `with` block ends.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `temporary_path.replace`, `tempfile.NamedTemporaryFile`, `Path`, `pending_directory.mkdir`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/testing/result_generation.py:176 (regenerate_verbalization_results)`
- Test references: `test/krrood_test/conftest.py:159 (generate_sqlalchemy_interface)`, `test/krrood_test/test_eql/test_verbalization/test_result_generation.py:76 (test_a_replacement_is_written_where_pytest_does_not_collect)`, `test/krrood_test/test_eql/test_verbalization/test_result_generation.py:88 (test_a_replacement_replaces_the_destination_once_written)`

### Class `VerbalizationResultGenerator`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/testing/result_generation.py:L78-L157`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/testing/result_generation.py#L78-L157) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 2 test

Renders the Python source of a `results` snapshot module for a
`VerbalizationResultsOfPackage`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `snapshot` | `VerbalizationResultsOfPackage` | *(required)* | The snapshot whose covered callables and renderings this generator emits. |
| `code_generator` | `CodeGenerator` | `field(init=False)` | Renderer bound to this package's templates directory. |

#### `VerbalizationResultGenerator.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/testing/result_generation.py:L94-L96`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/testing/result_generation.py#L94-L96) (3 LOC)

```python
def __post_init__(self)
```

**Explanation:** Initializes the Jinja `CodeGenerator` backing verbalization snapshot generation by pointing it at the bundled `templates` directory resolved through `importlib.resources.files(__package__)`.

**Implementation Details:**
- Mutates state: `self.code_generator`
- Key calls: `CodeGenerator`, `str`, `importlib.resources.files`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `VerbalizationResultGenerator.covered_callables`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/testing/result_generation.py:L98-L109`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/testing/result_generation.py#L98-L109) (12 LOC)

```python
def covered_callables(self) -> tuple[type[SymbolicCallable], ...]
```

**Explanation:** The callables this generator emits an entry for.

**Returns:** `tuple[type[SymbolicCallable], ...]` — the discovered callables that implement their own verbalization fragment, in the order they appear in the generated module.

**Implementation Details:**
- Key calls: `tuple`, `self.snapshot.discovered_callables`, `self.snapshot.has_fragment`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/testing/result_generation.py:122 (VerbalizationResultGenerator.covered_results)`

#### `VerbalizationResultGenerator.covered_results`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/testing/result_generation.py:L111-L123`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/testing/result_generation.py#L111-L123) (13 LOC)

```python
def covered_results(self) -> tuple[VerbalizationResult, ...]
```

**Explanation:** The data the generated module declares.

**Returns:** `tuple[VerbalizationResult, ...]` — one `VerbalizationResult` per covered callable, built directly from the snapshot's own rendering.

**Implementation Details:**
- Key calls: `tuple`, `VerbalizationResult`, `self.snapshot.rendered_result`, `self.covered_callables`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/testing/result_generation.py:135 (VerbalizationResultGenerator.generate)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_result_generation.py:39 (test_generated_results_pass_their_own_snapshot_verification)`

#### `VerbalizationResultGenerator._entry`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/testing/result_generation.py:L126-L130`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/testing/result_generation.py#L126-L130) (5 LOC)

```python
@staticmethod
def _entry(*, result: VerbalizationResult) -> dict[str, Any]
```

**Explanation:** Formats a single `VerbalizationResult` into a template-context dictionary with `class_name` (`result.callable_class.__qualname__`) and Python-escaped `sentence` (`value_to_source(result.sentence)`) for emitting committed snapshot modules.

**Parameters:**
- `result`: `VerbalizationResult`

**Returns:** `dict[str, Any]`

**Implementation Details:**
- Key calls: `value_to_source`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/testing/result_generation.py:142 (VerbalizationResultGenerator.generate)`

#### `VerbalizationResultGenerator.generate`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/testing/result_generation.py:L132-L147`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/testing/result_generation.py#L132-L147) (16 LOC)

```python
def generate(self) -> str
```

**Explanation:** `VerbalizationResult` per covered callable.

**Returns:** `str` — the Python source of a module declaring `results`, one

**Implementation Details:**
- Key calls: `self.code_generator.render`, `self._entry`, `get_imports_from_types`, `self.covered_results`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/testing/result_generation.py:155 (VerbalizationResultGenerator.write)`

#### `VerbalizationResultGenerator.write`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/testing/result_generation.py:L149-L157`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/testing/result_generation.py#L149-L157) (9 LOC)

```python
def write(self, *, path: str | Path) -> None
```

**Explanation:** Render `generate` to *path* and format it with Ruff.

**Parameters:**
- `path`: `str | Path` — The file to write the generated module to.

**Returns:** `None`

**Implementation Details:**
- Key calls: `run_ruff_format_on_file`, `str`, `run_ruff_check_on_file`, `Path(path).write_text`, `Path`, `self.generate`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/testing/result_generation.py:177 (regenerate_verbalization_results)`
