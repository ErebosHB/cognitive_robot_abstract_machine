[Master Index](../../../../README.md) / [Package Guide (`experiments`)](../../../README.md)

# Module `experiments.live_session.cells`

- **Source:** [`experiments/src/experiments/live_session/cells.py`](../../../../../../experiments/src/experiments/live_session/cells.py) (67 lines)
- **Package / Subpackage:** `experiments`
- **Definitions:** 3 classes, 0 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Defines the cell-script parsing primitives (`CellMarker`, `Cell`, `CellScript`) used by CRAM's interactive live-session workflow (`.claude/skills/cram-live-session/scripts/perform_cells.py`). Splits Python scripts delimited by `# %% cell <title>` headers into ordered `Cell` objects holding human-readable titles and executable source blocks.

> **Module docstring:** The cells a live session performs: pieces of code, each one step a developer asked for.

## Contents

- **Classes:** [`CellMarker`](#class-cellmarker) (0 methods), [`Cell`](#class-cell) (0 methods), [`CellScript`](#class-cellscript) (1 methods)

## Classes

### Class `CellMarker`

**Source:** [`experiments/src/experiments/live_session/cells.py:L16-L24`](../../../../../../experiments/src/experiments/live_session/cells.py#L16-L24) | **Bases:** `StrEnum` | **Class references:** 1 prod, 2 test

The text that marks the cells of a cell script.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Cell`

**Source:** [`experiments/src/experiments/live_session/cells.py:L28-L41`](../../../../../../experiments/src/experiments/live_session/cells.py#L28-L41) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 9 prod, 0 test

One step of a live session, as code.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `title` | `str` | *(required)* | What the step does, in the developer's words. |
| `source` | `str` | *(required)* | The code of the step. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `CellScript`

**Source:** [`experiments/src/experiments/live_session/cells.py:L45-L67`](../../../../../../experiments/src/experiments/live_session/cells.py#L45-L67) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 10 test

The cells of a script, in the order they are written in.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `cells` | `list[Cell]` | *(required)* | The cells, first to last. |

#### `CellScript.from_file`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`experiments/src/experiments/live_session/cells.py:L56-L67`](../../../../../../experiments/src/experiments/live_session/cells.py#L56-L67) (12 LOC)

```python
@classmethod
def from_file(cls, *, path: Path) -> Self
```

**Explanation:** Reads a cell-delimited Python script from `path`, splits its text on `CellMarker.START` (`# %% cell `), discards any preamble before the first marker, and partitions each section at its first newline into `Cell(title=..., source=...)`. Active cross-package API invoked by `.claude/skills/cram-live-session/scripts/perform_cells.py` to replay developer live-session scripts.

**Parameters:**
- `path`: `Path` — A script whose cells each begin with a line starting with `CellMarker.START`; text before the first such line is no cell.

**Returns:** `Self` — The cells of the script.

**Implementation Details:**
- Key calls: `cls`, `marked_cell.partition`, `cells.append`, `Cell`, `path.read_text().split`, `path.read_text`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 8)
- Cross-package callers: `.claude/skills/cram-live-session/scripts/perform_cells.py:205 (main)`
- Test references: `test/experiments_test/live_session_test/test_cells.py:15 (test_a_cell_script_is_split_into_its_cells_in_order)`, `test/experiments_test/live_session_test/test_cells.py:24 (test_the_cells_of_a_script_hold_all_of_its_text)`, `test/experiments_test/live_session_test/test_session.py:62 (test_restoring_a_named_snapshot_puts_the_hinge_back)`, `test/experiments_test/live_session_test/test_session.py:85 (test_a_performed_cell_is_kept_with_its_reports)`, `test/experiments_test/live_session_test/test_session.py:98 (test_a_cell_is_performed_in_the_namespace_it_is_given)` (+3 more)
