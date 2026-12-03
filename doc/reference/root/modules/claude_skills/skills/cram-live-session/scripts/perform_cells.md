[Master Index](../../../../../../README.md) / [Package Guide (`root`)](../../../../../README.md)

# Module `.claude.skills.cram-live-session.scripts.perform_cells`

- **Source:** [`.claude/skills/cram-live-session/scripts/perform_cells.py`](../../../../../../../../.claude/skills/cram-live-session/scripts/perform_cells.py) (214 lines)
- **Package / Subpackage:** `.claude`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 4 classes, 2 top-level functions, 7 total functions/methods (7 active, 0 test-only, 0 unreferenced)

## Overview

Container-side Jupyter client runner invoked by `live_kernel.py` inside the CRAM Docker container to execute cell-delimited Python scripts against a running IPython kernel. Using `jupyter_client.BlockingKernelClient`, `KernelConnection` connects to the kernel's `kernel.json`, streams `stream`, `execute_result`, `display_data`, and `error` IOPub messages in real time via `KernelOutputLog`, and exits non-zero on execution errors. In default cell mode, it parses `# %% cell ...` sections with `experiments.live_session.cells.CellScript.from_file`, slices them via `--cells FIRST:LAST`, and executes each cell through the kernel's `session.perform(...)` API so execution history and MuJoCo snapshots remain revertible and replayable; `--raw` mode bypasses session history for setup or diagnostic measurements.

> **Module docstring:** Send a cell script to the live session kernel and log what it prints as it prints it.
Runs where the kernel runs, with CRAM on the path::

    perform_cells.py SCRIPT               # perform every cell through the session
    perform_cells.py SCRIPT --cells 2:4   # perform cells 2 and 3
    perform_cells.py SCRIPT --raw         # run the whole file, outside the session

A performed cell is kept in the session's history, so it can be reverted or replayed; a
raw run is not. The exit status is 1 if the kernel reported an error.

## Contents

- **Top-Level Functions:** [`perform_code`](#perform_code), [`main`](#main)
- **Classes:** [`KernelMessageType`](#class-kernelmessagetype) (0 methods), [`ExecutionStatus`](#class-executionstatus) (0 methods), [`KernelOutputLog`](#class-kerneloutputlog) (3 methods), [`KernelConnection`](#class-kernelconnection) (2 methods)

## Top-Level Functions

### `perform_code`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`.claude/skills/cram-live-session/scripts/perform_cells.py:L164-L175`](../../../../../../../../.claude/skills/cram-live-session/scripts/perform_cells.py#L164-L175) (12 LOC)

```python
def perform_code(cell: Cell, session_name: str) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `cell`: `Cell` — A cell.
- `session_name`: `str` — The name the kernel holds its live session under.

**Returns:** `str` — Code that makes the kernel's session perform the cell in the kernel's own namespace.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within .claude (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `.claude/skills/cram-live-session/scripts/perform_cells.py:209 (main)`

### `main`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`.claude/skills/cram-live-session/scripts/perform_cells.py:L178-L210`](../../../../../../../../.claude/skills/cram-live-session/scripts/perform_cells.py#L178-L210) (33 LOC)

```python
def main() -> None
```

**Explanation:** Container-side CLI entry point invoked inside the CRAM Docker container by `live_kernel.py send_script` (or directly in the container). It parses the target `script`, optional `--cells FIRST:LAST` slice, `--raw` flag, `--session-name`, `--connection-file`, and `--timeout-seconds`, creates a `KernelConnection`, and either executes the entire script text directly (`--raw`, exiting `0` or `1`) or parses cells via `CellScript.from_file`, slices them, logs each cell header, and executes each selected cell wrapped in `perform_code` so `session.perform(...)` records history and snapshots, aborting with exit code `1` on the first failing cell.

**Contract (Docstring):** Parse the command line and send the script.

**Returns:** `None`

**Implementation Details:**
- Key calls: `list`, `enumerate`, `kernel.output_log.log_cell_start`, `kernel.execute`, `perform_code`, `sys.exit`, `slice`, `int`, `CellScript.from_file`, `arguments.cells.partition` (+8 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `.claude/skills/cram-live-session/scripts/perform_cells.py:214 (<module>)`

## Classes

### Class `KernelMessageType`

**Source:** [`.claude/skills/cram-live-session/scripts/perform_cells.py:L33-L57`](../../../../../../../../.claude/skills/cram-live-session/scripts/perform_cells.py#L33-L57) | **Bases:** `StrEnum` | **Class references:** 3 prod, 0 test

The types of the messages a kernel publishes while it executes code, which the
output log shows.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ExecutionStatus`

**Source:** [`.claude/skills/cram-live-session/scripts/perform_cells.py:L60-L68`](../../../../../../../../.claude/skills/cram-live-session/scripts/perform_cells.py#L60-L68) | **Bases:** `StrEnum` | **Class references:** 1 prod, 0 test

How the kernel says an execution ended.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `KernelOutputLog`

**Source:** [`.claude/skills/cram-live-session/scripts/perform_cells.py:L72-L107`](../../../../../../../../.claude/skills/cram-live-session/scripts/perform_cells.py#L72-L107) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

Logs what a kernel prints, the cells it is sent and how each execution ended.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `logger` | `logging.Logger` | `field(default_factory=lambda: logging.getLogger(__name__))` | The logger everything is written to. |

#### `KernelOutputLog.log_message`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`.claude/skills/cram-live-session/scripts/perform_cells.py:L83-L94`](../../../../../../../../.claude/skills/cram-live-session/scripts/perform_cells.py#L83-L94) (12 LOC)

```python
@called_positionally
def log_message(self, message: dict[str, Any]) -> None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `message`: `dict[str, Any]` — A message the kernel published while executing.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.logger.info`, `content['text'].rstrip`, `content['data'].get`, `self.logger.error`, `'\n'.join`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within .claude (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `.claude/skills/cram-live-session/scripts/perform_cells.py:153 (KernelConnection.execute)`

#### `KernelOutputLog.log_cell_start`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`.claude/skills/cram-live-session/scripts/perform_cells.py:L96-L101`](../../../../../../../../.claude/skills/cram-live-session/scripts/perform_cells.py#L96-L101) (6 LOC)

```python
def log_cell_start(self, *, index: int, cell: Cell) -> None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `index`: `int` — The position of the cell in its script.
- `cell`: `Cell` — The cell about to be performed.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.logger.info`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within .claude (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `.claude/skills/cram-live-session/scripts/perform_cells.py:208 (main)`

#### `KernelOutputLog.log_status`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`.claude/skills/cram-live-session/scripts/perform_cells.py:L103-L107`](../../../../../../../../.claude/skills/cram-live-session/scripts/perform_cells.py#L103-L107) (5 LOC)

```python
def log_status(self, *, status: str) -> None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `status`: `str` — How the kernel said an execution ended.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.logger.info`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within .claude (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `.claude/skills/cram-live-session/scripts/perform_cells.py:157 (KernelConnection.execute)`

### Class `KernelConnection`

**Source:** [`.claude/skills/cram-live-session/scripts/perform_cells.py:L114-L158`](../../../../../../../../.claude/skills/cram-live-session/scripts/perform_cells.py#L114-L158) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

A connection to a running Jupyter kernel.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `connection_file` | `Path` | *(required)* | The connection file the kernel was started with. |
| `timeout` | `timedelta` | *(required)* | How long one execution may take before the client gives up waiting for it. |
| `output_log` | `KernelOutputLog` | `field(default_factory=KernelOutputLog)` | Where the kernel's output goes. |
| `client` | `BlockingKernelClient` | `field(init=False)` | The client talking to the kernel. |

#### `KernelConnection.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`.claude/skills/cram-live-session/scripts/perform_cells.py:L139-L142`](../../../../../../../../.claude/skills/cram-live-session/scripts/perform_cells.py#L139-L142) (4 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Dataclass post-initialization hook that establishes the ZMQ client connection to the running IPython kernel. It instantiates a `jupyter_client.BlockingKernelClient` pointing at `self.connection_file`, loads the JSON port/key metadata with `load_connection_file()`, and opens the shell/IOPub/stdin/heartbeat channels via `start_channels()` so `execute` can stream interactive execution output.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.client`
- Key calls: `self.client.start_channels`, `self.client.load_connection_file`, `BlockingKernelClient`, `str`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `KernelConnection.execute`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`.claude/skills/cram-live-session/scripts/perform_cells.py:L144-L158`](../../../../../../../../.claude/skills/cram-live-session/scripts/perform_cells.py#L144-L158) (15 LOC)

```python
def execute(self, *, code: str) -> bool
```

**Explanation:** Submits a Python code string to the connected IPython kernel using `BlockingKernelClient.execute_interactive`, streaming every IOPub message to `self.output_log.log_message` as it arrives within `self.timeout`. Logs the final reply status (`[status: <status>]`) via `output_log.log_status` and returns `True` iff the kernel reported `ExecutionStatus.OK` (`"ok"`).

**Contract (Docstring):** Run code in the kernel, logging its output as it arrives.

**Parameters:**
- `code`: `str` — The code.

**Returns:** `bool` — Whether the kernel reported no error.

**Implementation Details:**
- Key calls: `self.output_log.log_status`, `self.client.execute_interactive`, `self.timeout.total_seconds`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within .claude (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `.claude/skills/cram-live-session/scripts/perform_cells.py:203 (main)`, `.claude/skills/cram-live-session/scripts/perform_cells.py:209 (main)`
