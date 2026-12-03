[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-core`)](../../../README.md)

# Module `krrood.class_diagrams.progress_report`

- **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/progress_report.py`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/progress_report.py) (117 lines)
- **Package / Subpackage:** `krrood/krrood-core`
- **Definitions:** 3 classes, 2 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Implements structured stdout progress reporting (`ClassDiagramProgress`, `ProgressEnvironmentVariable`, `is_progress_wanted()`, `report_progress()`) activated when `KRROOD_REPORT_CLASS_DIAGRAM_PROGRESS` is set, letting parent processes parse `krrood-class-diagram-progress {...}` JSON lines while large package diagrams resolve field types.

> **Module docstring:** What a class diagram reports about its own building.

Building a diagram of a large package resolves the type of every field of every class
and takes long enough to be worth watching. A process that starts another one to do it
sees only its output, so the progress is written there, one line per class, for that
process to read back.

## Contents

- **Top-Level Functions:** [`is_progress_wanted`](#is_progress_wanted), [`report_progress`](#report_progress)
- **Classes:** [`ProgressEnvironmentVariable`](#class-progressenvironmentvariable) (0 methods), [`ProgressField`](#class-progressfield) (0 methods), [`ClassDiagramProgress`](#class-classdiagramprogress) (2 methods)

## Top-Level Functions

### `is_progress_wanted`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/progress_report.py:L96-L102`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/progress_report.py#L96-L102) (7 LOC)

```python
def is_progress_wanted() -> bool
```

**Explanation:** Checks whether the `KRROOD_REPORT_CLASS_DIAGRAM_PROGRESS` environment variable is set to a non-empty string so `ClassDiagram._create_association_relations` only prints progress lines when a parent runner is listening.

**Contract (Docstring):** Whether whoever started this process reads progress reports.

**Returns:** `bool` — Whether to report.

**Implementation Details:**
- Key calls: `bool`, `os.environ.get`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 1)
- Cross-package callers: `cognitive_robot_abstract_machine/orm_generation.py:94 (run_generator)`
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:1025 (ClassDiagram._create_association_relations)`
- Test references: `test/cognitive_robot_abstract_machine_test/dataset/generate_orm.py:147 (main)`

### `report_progress`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/progress_report.py:L105-L117`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/progress_report.py#L105-L117) (13 LOC)

```python
def report_progress(class_name: str, total_classes: int) -> None
```

**Explanation:** Write one finished class to the output the starting process reads.

**Parameters:**
- `class_name`: `str` — Name of the class that is done.
- `total_classes`: `int` — How many classes the diagram holds.

**Returns:** `None`

**Implementation Details:**
- Key calls: `print`, `ClassDiagramProgress(class_name=class_name, total_classes=total_classes).to_line`, `ClassDiagramProgress`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:1060 (ClassDiagram._create_association_relations)`
- Test references: `test/cognitive_robot_abstract_machine_test/dataset/generate_orm.py:149 (main)`

## Classes

### Class `ProgressEnvironmentVariable`

**Source:** [`krrood/krrood-core/src/krrood/class_diagrams/progress_report.py:L24-L32`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/progress_report.py#L24-L32) | **Bases:** `StrEnum` | **Class references:** 3 prod, 3 test

Environment variables asking a class diagram to report its progress.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ProgressField`

**Source:** [`krrood/krrood-core/src/krrood/class_diagrams/progress_report.py:L35-L48`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/progress_report.py#L35-L48) | **Bases:** `StrEnum` | **Class references:** 4 prod, 0 test

Names a report carries its parts under.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ClassDiagramProgress`

**Source:** [`krrood/krrood-core/src/krrood/class_diagrams/progress_report.py:L52-L93`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/progress_report.py#L52-L93) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 6 test

One class of a diagram, finished.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `class_name` | `str` | *(required)* | Name of the class whose relations were just created. |
| `total_classes` | `int` | *(required)* | How many classes the diagram holds, so a reader knows what to count towards. |

#### `ClassDiagramProgress.from_line`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/progress_report.py:L68-L81`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/progress_report.py#L68-L81) (14 LOC)

```python
@classmethod
def from_line(cls, *, line: str) -> ClassDiagramProgress | None
```

**Explanation:** Parses one stdout line produced by a child process, returning `None` if it does not begin with `LINE_PREFIX` (`"krrood-class-diagram-progress "`), or decoding the trailing JSON object into a `ClassDiagramProgress(class_name, total_classes)` instance. Used by cross-package tooling scripts that monitor class-diagram generation.

**Contract (Docstring):** Read a report back from a line of a process's output.

**Parameters:**
- `line`: `str` — One line of output, of any kind.

**Returns:** `ClassDiagramProgress | None` — The report the line carries, or nothing when it carries none.

**Implementation Details:**
- Key calls: `cls`, `json.loads`, `len`, `line.startswith`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 1, tests: 5)
- Cross-package callers: `cognitive_robot_abstract_machine/orm_interfaces.py:345 (GenerationOutput.read)`
- Test references: `test/cognitive_robot_abstract_machine_test/dataset/generate_orm.py:109 (read_generation_log)`, `test/krrood_test/test_class_diagram/test_progress_report.py:18 (test_a_report_survives_being_written_and_read_back)`, `test/krrood_test/test_class_diagram/test_progress_report.py:23 (test_a_line_of_logging_carries_no_report)`, `test/krrood_test/test_class_diagram/test_progress_report.py:43 (reported)`, `test/krrood_test/test_class_diagram/test_progress_report.py:41 (reported)`

#### `ClassDiagramProgress.to_line`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/progress_report.py:L83-L93`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/progress_report.py#L83-L93) (11 LOC)

```python
def to_line(self) -> str
```

**Explanation:** Render this report as one line of output.

**Returns:** `str` — The line, without its terminating line break.

**Implementation Details:**
- Key calls: `json.dumps`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/progress_report.py:113 (report_progress)`
- Test references: `test/cognitive_robot_abstract_machine_test/dataset/generate_orm.py:163 (main)`, `test/krrood_test/test_class_diagram/test_progress_report.py:18 (test_a_report_survives_being_written_and_read_back)`
