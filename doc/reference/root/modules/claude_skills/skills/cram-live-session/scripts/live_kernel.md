[Master Index](../../../../../../README.md) / [Package Guide (`root`)](../../../../../README.md)

# Module `.claude.skills.cram-live-session.scripts.live_kernel`

- **Source:** [`.claude/skills/cram-live-session/scripts/live_kernel.py`](../../../../../../../../.claude/skills/cram-live-session/scripts/live_kernel.py) (734 lines)
- **Package / Subpackage:** `.claude`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 9 classes, 3 top-level functions, 24 total functions/methods (24 active, 0 test-only, 0 unreferenced)

## Overview

Host-side CLI controller that drives a persistent IPython kernel running inside a Docker container on a remote SSH host for interactive CRAM robot sessions. It multiplexes all SSH calls over a single persistent `ControlMaster` Unix socket (`~/.ssh/live-kernel-%C`), executes container commands detached via `docker exec -d` to avoid hang-on-exit issues, and streams output back from a shared host/container exchange directory using `tail -F` and a non-blocking `selectors.DefaultSelector` loop (`RunOutputFollower`). It also detects silent deadlocks via `/proc/<pid>/stat` CPU tick sampling, supports interrupting the remote kernel with `SIGINT`, and exposes `start`, `perform`, `raw`, `wait`, `status`, and `interrupt` subcommands configured via `LIVE_*` environment defaults.

> **Module docstring:** Drive the live session kernel in a container on a remote server from this machine::

    live_kernel.py start [--template FILE]   start the kernel, then set the session up
    live_kernel.py perform FILE [--cells A:B] perform FILE's cells through the session
    live_kernel.py raw FILE                  run FILE as it is, outside the session
    live_kernel.py wait NAME                 keep following the output of an earlier run
    live_kernel.py status                    whether the kernel computes or sleeps
    live_kernel.py interrupt                 raise KeyboardInterrupt in the kernel

Commands run detached inside the container and write their output to the exchange
directory, because an attached `docker exec` can hang on exit; that output streams
back as it is written. Every call to the server shares one ssh connection. Every option
defaults to the `LIVE_*` environment variable of the same name.

## Contents

- **Top-Level Functions:** [`option_with_environment_default`](#option_with_environment_default), [`parse_command_line`](#parse_command_line), [`main`](#main)
- **Classes:** [`SkillPath`](#class-skillpath) (0 methods), [`SessionFile`](#class-sessionfile) (0 methods), [`Command`](#class-command) (0 methods), [`LogMarker`](#class-logmarker) (0 methods), [`RunEndExitStatus`](#class-runendexitstatus) (0 methods), [`SecureShellOption`](#class-secureshelloption) (0 methods), [`RemoteContainer`](#class-remotecontainer) (6 methods), [`LiveKernel`](#class-livekernel) (8 methods), [`RunOutputFollower`](#class-runoutputfollower) (7 methods)

## Top-Level Functions

### `option_with_environment_default`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`.claude/skills/cram-live-session/scripts/live_kernel.py:L614-L634`](../../../../../../../../.claude/skills/cram-live-session/scripts/live_kernel.py#L614-L634) (21 LOC)

```python
def option_with_environment_default(parser: argparse.ArgumentParser, name: str, default: str | None=None, **options) -> None
```

**Explanation:** Helper that registers a `--<name>` option on `parser` whose default is read from the corresponding `LIVE_<NAME>` environment variable (upper-cased with hyphens converted to underscores), falling back to `default`. Marks the option `required=True` automatically whenever neither the environment variable nor an explicit fallback default is supplied, unifying CLI flags and `LIVE_*` environment configuration across all nine global options.

**Contract (Docstring):** Add an option that defaults to the `LIVE_*` environment variable of its name.

**Parameters:**
- `parser`: `argparse.ArgumentParser` — The parser.
- `name`: `str` — The option's name, without dashes.
- `default`: `str | None` = `None` — The value when neither the option nor the variable is given; the option is required when there is none.
- `**options` — Further arguments of the option.

**Returns:** `None`

**Implementation Details:**
- Key calls: `parser.add_argument`, `os.environ.get`, `name.upper().replace`, `name.upper`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within .claude (9 sites) (cross-pkg: 0, intra-pkg: 9, dynamic: 0, tests: 0)
- Intra-package callers: `.claude/skills/cram-live-session/scripts/live_kernel.py:644 (parse_command_line)`, `.claude/skills/cram-live-session/scripts/live_kernel.py:645 (parse_command_line)`, `.claude/skills/cram-live-session/scripts/live_kernel.py:646 (parse_command_line)`, `.claude/skills/cram-live-session/scripts/live_kernel.py:647 (parse_command_line)`, `.claude/skills/cram-live-session/scripts/live_kernel.py:650 (parse_command_line)`, `.claude/skills/cram-live-session/scripts/live_kernel.py:653 (parse_command_line)` (+3 more)

### `parse_command_line`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`.claude/skills/cram-live-session/scripts/live_kernel.py:L637-L677`](../../../../../../../../.claude/skills/cram-live-session/scripts/live_kernel.py#L637-L677) (41 LOC)

```python
def parse_command_line() -> argparse.Namespace
```

**Explanation:** Constructs the `argparse.ArgumentParser` for `live_kernel.py`, registering nine global options backed by `LIVE_*` environment variable defaults via `option_with_environment_default` (`--server`, `--container`, `--exchange-on-server`, `--exchange-in-container`, `--repository-in-container`, `--environment-script`, `--session-directory`, `--wait-seconds`, `--silence-seconds`) and six required subcommands (`start`, `perform`, `raw`, `wait`, `status`, `interrupt`). For `start`, `--template` defaults to `.claude/skills/cram-live-session/templates/robocasa_session.py` resolved relative to the repository root (`Path(__file__).resolve().parents[4]`); for `perform`, `--cells` defaults to `":"` to run all cells.

**Returns:** `argparse.Namespace` — The parsed command line.

**Implementation Details:**
- Key calls: `parser.parse_args`, `commands.add_parser`, `commands.add_parser(Command.WAIT).add_argument`, `commands.add_parser(Command.RAW).add_argument`, `perform.add_argument`, `start.add_argument`, `Path(__file__).resolve`, `Path`, `parser.add_subparsers`, `option_with_environment_default` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within .claude (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `.claude/skills/cram-live-session/scripts/live_kernel.py:685 (main)`

### `main`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`.claude/skills/cram-live-session/scripts/live_kernel.py:L680-L730`](../../../../../../../../.claude/skills/cram-live-session/scripts/live_kernel.py#L680-L730) (51 LOC)

```python
def main() -> None
```

**Explanation:** Primary CLI entry point for `.claude/skills/cram-live-session/scripts/live_kernel.py` invoked by developers or Claude agents from the host machine. Configures stdout logging, parses CLI/environment options with `parse_command_line`, instantiates `RemoteContainer` and `LiveKernel`, and dispatches on `arguments.command`: `start`, `perform`, `raw`, and `wait` exit with the remote run's exit status or `RunEndExitStatus` code, `status` samples kernel CPU ticks over `busy_check_period` via `/proc/<pid>/stat`, and `interrupt` sends `SIGINT` to the container's `ipykernel_launcher` process.

**Contract (Docstring):** Run the command the command line names.

**Returns:** `None`

**Implementation Details:**
- Key calls: `sys.exit`, `kernel.start`, `kernel.send_script`, `kernel.follow`, `logger.info`, `kernel.container.cpu_ticks`, `kernel.interrupt`, `LiveKernel`, `RemoteContainer`, `timedelta` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `.claude/skills/cram-live-session/scripts/live_kernel.py:734 (<module>)`

## Classes

### Class `SkillPath`

**Source:** [`.claude/skills/cram-live-session/scripts/live_kernel.py:L40-L58`](../../../../../../../../.claude/skills/cram-live-session/scripts/live_kernel.py#L40-L58) | **Bases:** `StrEnum` | **Class references:** 3 prod, 0 test

The files of this skill, relative to the repository root.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SessionFile`

**Source:** [`.claude/skills/cram-live-session/scripts/live_kernel.py:L61-L69`](../../../../../../../../.claude/skills/cram-live-session/scripts/live_kernel.py#L61-L69) | **Bases:** `StrEnum` | **Class references:** 1 prod, 0 test

The files of a session, in its session directory.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Command`

**Source:** [`.claude/skills/cram-live-session/scripts/live_kernel.py:L72-L105`](../../../../../../../../.claude/skills/cram-live-session/scripts/live_kernel.py#L72-L105) | **Bases:** `StrEnum` | **Class references:** 12 prod, 0 test

The commands of this script.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `LogMarker`

**Source:** [`.claude/skills/cram-live-session/scripts/live_kernel.py:L108-L116`](../../../../../../../../.claude/skills/cram-live-session/scripts/live_kernel.py#L108-L116) | **Bases:** `StrEnum` | **Class references:** 3 prod, 0 test

The text that marks a line of a run's output.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `RunEndExitStatus`

**Source:** [`.claude/skills/cram-live-session/scripts/live_kernel.py:L119-L143`](../../../../../../../../.claude/skills/cram-live-session/scripts/live_kernel.py#L119-L143) | **Bases:** `IntEnum` | **Class references:** 4 prod, 0 test

How following a run ended, as the exit status of this script; a run that finished
ends it with its own exit status instead.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SecureShellOption`

**Source:** [`.claude/skills/cram-live-session/scripts/live_kernel.py:L146-L164`](../../../../../../../../.claude/skills/cram-live-session/scripts/live_kernel.py#L146-L164) | **Bases:** `StrEnum` | **Class references:** 3 prod, 0 test

The ssh client options this script sets.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `RemoteContainer`

**Source:** [`.claude/skills/cram-live-session/scripts/live_kernel.py:L171-L276`](../../../../../../../../.claude/skills/cram-live-session/scripts/live_kernel.py#L171-L276) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

A docker container on a server reachable by ssh.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `server` | `str` | *(required)* | The ssh destination of the server. |
| `container` | `str` | *(required)* | The name of the container. |
| `shared_connection_socket` | `Path` | `field(default_factory=lambda: Path.home() / '.ssh' / 'live-kernel-%C')` | The socket of the ssh connection every call shares; `%C` stands for a hash of the destination. Its path must stay shorter than a Unix socket's limit of 107 bytes. |
| `shared_connection_lifetime` | `timedelta` | `timedelta(minutes=10)` | How long the shared connection stays open after its last call. |

#### `RemoteContainer.secure_shell_command`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`.claude/skills/cram-live-session/scripts/live_kernel.py:L200-L215`](../../../../../../../../.claude/skills/cram-live-session/scripts/live_kernel.py#L200-L215) (16 LOC)

```python
@property
def secure_shell_command(self) -> list[str]
```

**Explanation:** Constructs the `ssh` command prefix targeting `self.server` configured with OpenSSH connection multiplexing (`ControlMaster=auto`, `ControlPath=<shared_connection_socket>`, `ControlPersist=<seconds>`). Sharing one persistent control socket across all status checks, uploads, detached launches, and `tail` streams eliminates repeated SSH handshake latency while keeping socket path lengths under Unix's 107-byte limit via `%C` hashing.

**Contract (Docstring):** The call of the ssh program to the server, sharing its connection, before the
remote command.

**Returns:** `list[str]`

**Implementation Details:**
- Key calls: `options.items`, `int`, `self.shared_connection_lifetime.total_seconds`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within .claude (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `.claude/skills/cram-live-session/scripts/live_kernel.py:224 (RemoteContainer.run_on_server)`, `.claude/skills/cram-live-session/scripts/live_kernel.py:236 (RemoteContainer.start_on_server)`

#### `RemoteContainer.run_on_server`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`.claude/skills/cram-live-session/scripts/live_kernel.py:L217-L228`](../../../../../../../../.claude/skills/cram-live-session/scripts/live_kernel.py#L217-L228) (12 LOC)

```python
def run_on_server(self, *, command: str, standard_input: str='') -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `command`: `str` — A shell command for the server.
- `standard_input`: `str` = `''` — What the command reads from its standard input.

**Returns:** `str` — What the command printed.

**Implementation Details:**
- Key calls: `subprocess.run`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within .claude (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 0)
- Intra-package callers: `.claude/skills/cram-live-session/scripts/live_kernel.py:256 (RemoteContainer.process_id_on_server)`, `.claude/skills/cram-live-session/scripts/live_kernel.py:272 (RemoteContainer.cpu_ticks)`, `.claude/skills/cram-live-session/scripts/live_kernel.py:374 (LiveKernel.start)`, `.claude/skills/cram-live-session/scripts/live_kernel.py:435 (LiveKernel.run_detached)`, `.claude/skills/cram-live-session/scripts/live_kernel.py:476 (LiveKernel.interrupt)`

#### `RemoteContainer.start_on_server`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`.claude/skills/cram-live-session/scripts/live_kernel.py:L230-L240`](../../../../../../../../.claude/skills/cram-live-session/scripts/live_kernel.py#L230-L240) (11 LOC)

```python
def start_on_server(self, *, command: str) -> subprocess.Popen[bytes]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `command`: `str` — A shell command for the server.

**Returns:** `subprocess.Popen[bytes]` — The running command, its output unbuffered, to read as it is printed.

**Implementation Details:**
- Key calls: `subprocess.Popen`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within .claude (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `.claude/skills/cram-live-session/scripts/live_kernel.py:449 (LiveKernel.follow)`

#### `RemoteContainer.detached_container_command`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`.claude/skills/cram-live-session/scripts/live_kernel.py:L242-L248`](../../../../../../../../.claude/skills/cram-live-session/scripts/live_kernel.py#L242-L248) (7 LOC)

```python
def detached_container_command(self, *, command: str) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `command`: `str` — A shell command for inside the container.

**Returns:** `str` — The server's shell command starting it inside the container without waiting for it.

**Implementation Details:**
- Key calls: `shlex.quote`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within .claude (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `.claude/skills/cram-live-session/scripts/live_kernel.py:375 (LiveKernel.start)`, `.claude/skills/cram-live-session/scripts/live_kernel.py:430 (LiveKernel.run_detached)`, `.claude/skills/cram-live-session/scripts/live_kernel.py:477 (LiveKernel.interrupt)`

#### `RemoteContainer.process_id_on_server`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`.claude/skills/cram-live-session/scripts/live_kernel.py:L250-L262`](../../../../../../../../.claude/skills/cram-live-session/scripts/live_kernel.py#L250-L262) (13 LOC)

```python
def process_id_on_server(self, *, command_line_part: str) -> int | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `command_line_part`: `str` — Text the process's command line contains.

**Returns:** `int | None` — The server's id of the first such process in the container; none if no process matches.

**Implementation Details:**
- Key calls: `self.run_on_server(command=f'docker top {self.container} -o pid,args').splitlines`, `self.run_on_server`, `line.strip().split`, `line.strip`, `int`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within .claude (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `.claude/skills/cram-live-session/scripts/live_kernel.py:351 (LiveKernel.process_id)`

#### `RemoteContainer.cpu_ticks`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`.claude/skills/cram-live-session/scripts/live_kernel.py:L264-L276`](../../../../../../../../.claude/skills/cram-live-session/scripts/live_kernel.py#L264-L276) (13 LOC)

```python
def cpu_ticks(self, *, process_id: int, duration: timedelta) -> int
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `process_id`: `int` — The server's id of a process.
- `duration`: `timedelta` — How long to count.

**Returns:** `int` — The CPU ticks the process used in that time.

**Implementation Details:**
- Key calls: `int`, `self.run_on_server`, `duration.total_seconds`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within .claude (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `.claude/skills/cram-live-session/scripts/live_kernel.py:466 (LiveKernel.is_sleeping)`, `.claude/skills/cram-live-session/scripts/live_kernel.py:719 (main)`

### Class `LiveKernel`

**Source:** [`.claude/skills/cram-live-session/scripts/live_kernel.py:L283-L481`](../../../../../../../../.claude/skills/cram-live-session/scripts/live_kernel.py#L283-L481) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

The live session kernel in a remote container, and the directory both sides share.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `container` | `RemoteContainer` | *(required)* | The container the kernel runs in. |
| `exchange_on_server` | `PurePosixPath` | *(required)* | The server's side of a directory mounted into the container. |
| `exchange_in_container` | `PurePosixPath` | *(required)* | The container's side of that directory. |
| `repository_in_container` | `PurePosixPath` | *(required)* | The repository inside the container. |
| `environment_script` | `PurePosixPath` | *(required)* | The script inside the container that puts CRAM and ROS on the paths. |
| `session_directory` | `PurePosixPath` | *(required)* | The directory inside the container holding the kernel's connection file and log. |
| `wait` | `timedelta` | *(required)* | How long to follow a run before leaving it running. |
| `silence` | `timedelta` | *(required)* | How long the kernel may sleep without output before it counts as deadlocked. |
| `busy_check_period` | `timedelta` | `timedelta(seconds=5)` | How long the kernel's CPU use is counted to tell whether it computes or sleeps. |
| `busy_cpu_ticks` | `int` | `20` | The fewest CPU ticks in a `busy_check_period` of a kernel that computes rather than sleeps. |

#### `LiveKernel.connection_file`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`.claude/skills/cram-live-session/scripts/live_kernel.py:L340-L344`](../../../../../../../../.claude/skills/cram-live-session/scripts/live_kernel.py#L340-L344) (5 LOC)

```python
@property
def connection_file(self) -> PurePosixPath
```

**Explanation:** The kernel's connection file inside the container.

**Returns:** `PurePosixPath` — Returns `self.session_directory / SessionFile.KERNEL_CONNECTION`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within .claude (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 2, tests: 0)
- Intra-package callers: `.claude/skills/cram-live-session/scripts/live_kernel.py:352 (LiveKernel.process_id)`, `.claude/skills/cram-live-session/scripts/live_kernel.py:382 (LiveKernel.start)`, `.claude/skills/cram-live-session/scripts/live_kernel.py:401 (LiveKernel.send_script)`, `.claude/skills/cram-live-session/scripts/live_kernel.py:479 (LiveKernel.interrupt)`

#### `LiveKernel.process_id`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`.claude/skills/cram-live-session/scripts/live_kernel.py:L347-L353`](../../../../../../../../.claude/skills/cram-live-session/scripts/live_kernel.py#L347-L353) (7 LOC)

```python
@property
def process_id(self) -> int | None
```

**Explanation:** The server's id of the kernel's process; none if it does not run.

**Returns:** `int | None` — Returns `self.container.process_id_on_server(command_line_part=f'-m ipykernel_launcher -f {self.connection_file}')`.

**Implementation Details:**
- Key calls: `self.container.process_id_on_server`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within .claude (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `.claude/skills/cram-live-session/scripts/live_kernel.py:362 (LiveKernel.start)`, `.claude/skills/cram-live-session/scripts/live_kernel.py:596 (RunOutputFollower.check_silent_kernel)`, `.claude/skills/cram-live-session/scripts/live_kernel.py:715 (main)`

#### `LiveKernel.start`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`.claude/skills/cram-live-session/scripts/live_kernel.py:L355-L386`](../../../../../../../../.claude/skills/cram-live-session/scripts/live_kernel.py#L355-L386) (32 LOC)

```python
def start(self, *, template: Path) -> int
```

**Explanation:** Starts the persistent IPython kernel inside the remote container if it is not already running, waits until `kernel.json` appears, and initializes the live session by running `template` in raw mode. If `self.process_id` is already present, it logs an informational hint to re-run the template with `raw` and returns `0` without restarting the kernel. Otherwise it launches `.claude/skills/cram-live-session/scripts/start_session.sh` detached via `docker exec -d` with `LIVE_REPOSITORY`, `LIVE_ENVIRONMENT_SCRIPT`, and `LIVE_SESSION_DIRECTORY` set, polls for `self.connection_file` through `run_detached(name="kernel_start", ...)`, and on success delegates to `self.send_script(script=template, perform_arguments=["--raw"])`.

**Contract (Docstring):** Start the kernel, wait for it, and set the session up with a cell script.

**Parameters:**
- `template`: `Path` — The cell script setting the session up, run raw.

**Returns:** `int` — The setup run's exit status, or how following it ended.

**Implementation Details:**
- Key calls: `self.send_script`, `self.run_detached`, `self.container.run_on_server`, `self.container.detached_container_command`, `' '.join`, `settings.items`, `logger.info`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within .claude (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `.claude/skills/cram-live-session/scripts/live_kernel.py:700 (main)`

#### `LiveKernel.send_script`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`.claude/skills/cram-live-session/scripts/live_kernel.py:L388-L410`](../../../../../../../../.claude/skills/cram-live-session/scripts/live_kernel.py#L388-L410) (23 LOC)

```python
def send_script(self, *, script: Path, perform_arguments: list[str]) -> int
```

**Explanation:** Uploads a local Python cell script to the server/container exchange directory and executes it against the remote IPython kernel via `perform_cells.py`. Constructs the container-side argument list (`<exchange_in_container>/<stem>.py`, caller-provided `perform_arguments` such as `--cells` or `--raw`, and `--connection-file`), then delegates to `run_detached` to source `environment_script` inside `repository_in_container` and run `python -u .claude/skills/cram-live-session/scripts/perform_cells.py`.

**Contract (Docstring):** Copy a cell script to the exchange directory and send it to the kernel.

**Parameters:**
- `script`: `Path` — The cell script on this machine.
- `perform_arguments`: `list[str]` — The arguments of the perform script after the file.

**Returns:** `int` — The run's exit status, or how following it ended.

**Implementation Details:**
- Key calls: `self.run_detached`, `shlex.join`, `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within .claude (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `.claude/skills/cram-live-session/scripts/live_kernel.py:386 (LiveKernel.start)`, `.claude/skills/cram-live-session/scripts/live_kernel.py:710 (main)`, `.claude/skills/cram-live-session/scripts/live_kernel.py:703 (main)`

#### `LiveKernel.run_detached`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`.claude/skills/cram-live-session/scripts/live_kernel.py:L412-L439`](../../../../../../../../.claude/skills/cram-live-session/scripts/live_kernel.py#L412-L439) (28 LOC)

```python
def run_detached(self, *, name: str, command: str, script: Path | None=None) -> int
```

**Explanation:** Executes an arbitrary shell `command` detached inside the remote container, redirects its combined stdout/stderr to `<exchange_in_container>/<name>.log` followed by an `EXIT <status>` sentinel line, and streams the log back via `self.follow(name=name)`. Before launching `docker exec -d`, it removes any stale `<name>.log` on the server and—when `script` is provided—streams the local script's text over SSH stdin into `<exchange_on_server>/<name>.py` in a single compound SSH call. Used by both `LiveKernel.start` (for waiting on `kernel.json`) and `LiveKernel.send_script` (for invoking `perform_cells.py`) to avoid `docker exec` attach hangs.

**Contract (Docstring):** Run a command in the container, its output going to the exchange directory, and
follow that output.

**Parameters:**
- `name`: `str` — The name of the run, which names its output file and its script.
- `command`: `str` — The command.
- `script`: `Path | None` = `None` — A file on this machine copied to the exchange directory before the command starts.

**Returns:** `int` — The run's exit status, or how following it ended.

**Implementation Details:**
- Key calls: `self.follow`, `self.container.run_on_server`, `' && '.join`, `script.read_text`, `steps.append`, `self.container.detached_container_command`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within .claude (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `.claude/skills/cram-live-session/scripts/live_kernel.py:380 (LiveKernel.start)`, `.claude/skills/cram-live-session/scripts/live_kernel.py:403 (LiveKernel.send_script)`

#### `LiveKernel.follow`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`.claude/skills/cram-live-session/scripts/live_kernel.py:L441-L457`](../../../../../../../../.claude/skills/cram-live-session/scripts/live_kernel.py#L441-L457) (17 LOC)

```python
def follow(self, *, name: str) -> int
```

**Explanation:** Streams the log file of a detached remote run (`<exchange_on_server>/<name>.log`) back to the host in real time using `tail -n +1 -F` over the multiplexed SSH connection. Delegates non-blocking reading, `EXIT <status>` sentinel parsing, wait-budget expiration, and silent-deadlock detection to `RunOutputFollower.follow()`, then terminates the `tail` subprocess and returns the resulting exit status. Invoked automatically by `run_detached` and directly by the `wait` subcommand to re-attach to long-running robot plans.

**Contract (Docstring):** Log a run's output as it is written, until the run ends, `wait` passes, or
the kernel sleeps through `silence` without output.

**Parameters:**
- `name`: `str` — The name of the run.

**Returns:** `int` — The run's exit status, or how following it ended.

**Implementation Details:**
- Key calls: `tail.terminate`, `RunOutputFollower(kernel=self, output=tail.stdout, name=name).follow`, `RunOutputFollower`, `self.container.start_on_server`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within .claude (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `.claude/skills/cram-live-session/scripts/live_kernel.py:439 (LiveKernel.run_detached)`, `.claude/skills/cram-live-session/scripts/live_kernel.py:713 (main)`

#### `LiveKernel.is_sleeping`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`.claude/skills/cram-live-session/scripts/live_kernel.py:L459-L470`](../../../../../../../../.claude/skills/cram-live-session/scripts/live_kernel.py#L459-L470) (12 LOC)

```python
def is_sleeping(self, *, process_id: int) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `process_id`: `int` — The server's id of the kernel's process.

**Returns:** `bool` — Whether the kernel used fewer than `busy_cpu_ticks` in a `busy_check_period`.

**Implementation Details:**
- Key calls: `self.container.cpu_ticks`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within .claude (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `.claude/skills/cram-live-session/scripts/live_kernel.py:600 (RunOutputFollower.check_silent_kernel)`

#### `LiveKernel.interrupt`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`.claude/skills/cram-live-session/scripts/live_kernel.py:L472-L481`](../../../../../../../../.claude/skills/cram-live-session/scripts/live_kernel.py#L472-L481) (10 LOC)

```python
def interrupt(self) -> None
```

**Explanation:** Raise `KeyboardInterrupt` in the kernel.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.container.run_on_server`, `self.container.detached_container_command`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within .claude (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `.claude/skills/cram-live-session/scripts/live_kernel.py:729 (main)`

### Class `RunOutputFollower`

**Source:** [`.claude/skills/cram-live-session/scripts/live_kernel.py:L488-L608`](../../../../../../../../.claude/skills/cram-live-session/scripts/live_kernel.py#L488-L608) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

Logs a run's output as it is written, until the run ends, the kernel's
`LiveKernel.wait` passes, or the kernel sleeps through its
`LiveKernel.silence` without output.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `kernel` | `LiveKernel` | *(required)* | The kernel performing the run. |
| `output` | `BinaryIO` | *(required)* | The run's output as it is written, unbuffered. |
| `name` | `str` | *(required)* | The name of the run. |
| `started` | `float` | `field(default_factory=time.monotonic)` | When following began, on the `time.monotonic` clock. |
| `last_output` | `float` | `field(default_factory=time.monotonic)` | When the run last printed or the kernel was last seen computing, on the `time.monotonic` clock. |
| `readable` | `selectors.DefaultSelector` | `field(default_factory=selectors.DefaultSelector)` | Tells when `output` has a line to read. |

#### `RunOutputFollower.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`.claude/skills/cram-live-session/scripts/live_kernel.py:L528-L529`](../../../../../../../../.claude/skills/cram-live-session/scripts/live_kernel.py#L528-L529) (2 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Dataclass initialization hook that registers the unbuffered `self.output` binary pipe (the stdout of the remote `ssh ... tail -F` process) with `self.readable` (`selectors.DefaultSelector`) for `selectors.EVENT_READ` readiness events. This allows `RunOutputFollower.line_arrives` to multiplex incoming output lines against both the total `wait` budget and the `silence` deadlock timer without blocking indefinitely.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.readable.register`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `RunOutputFollower.remaining_wait`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`.claude/skills/cram-live-session/scripts/live_kernel.py:L532-L536`](../../../../../../../../.claude/skills/cram-live-session/scripts/live_kernel.py#L532-L536) (5 LOC)

```python
@property
def remaining_wait(self) -> timedelta
```

**Explanation:** How long following goes on before the run is left running.

**Returns:** `timedelta` — Returns `self.kernel.wait - timedelta(seconds=time.monotonic() - self.started)`.

**Implementation Details:**
- Key calls: `timedelta`, `time.monotonic`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within .claude (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `.claude/skills/cram-live-session/scripts/live_kernel.py:549 (RunOutputFollower.follow)`, `.claude/skills/cram-live-session/scripts/live_kernel.py:567 (RunOutputFollower.line_arrives)`

#### `RunOutputFollower.silent`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`.claude/skills/cram-live-session/scripts/live_kernel.py:L539-L543`](../../../../../../../../.claude/skills/cram-live-session/scripts/live_kernel.py#L539-L543) (5 LOC)

```python
@property
def silent(self) -> timedelta
```

**Explanation:** How long the run has printed nothing.

**Returns:** `timedelta` — Returns `timedelta(seconds=time.monotonic() - self.last_output)`.

**Implementation Details:**
- Key calls: `timedelta`, `time.monotonic`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within .claude (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `.claude/skills/cram-live-session/scripts/live_kernel.py:567 (RunOutputFollower.line_arrives)`, `.claude/skills/cram-live-session/scripts/live_kernel.py:593 (RunOutputFollower.check_silent_kernel)`

#### `RunOutputFollower.follow`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`.claude/skills/cram-live-session/scripts/live_kernel.py:L545-L561`](../../../../../../../../.claude/skills/cram-live-session/scripts/live_kernel.py#L545-L561) (17 LOC)

```python
def follow(self) -> int
```

**Explanation:** Main event loop that streams output lines from a detached container run until the run completes, the overall wait deadline expires, or the kernel stalls. While `self.remaining_wait` is positive, it waits on `self.line_arrives()` via `selectors.DefaultSelector`, either processing the incoming line with `log_next_line()` or running `check_silent_kernel()` on timeout, returning immediately when either yields an exit status; when `wait` elapses with the run still active, it logs a `wait <name>` resume hint and returns `RunEndExitStatus.STILL_RUNNING` (3).

**Returns:** `int` — The run's exit status, or how following it ended.

**Implementation Details:**
- Key calls: `logger.warning`, `timedelta`, `self.line_arrives`, `self.log_next_line`, `self.check_silent_kernel`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within .claude (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `.claude/skills/cram-live-session/scripts/live_kernel.py:453 (LiveKernel.follow)`

#### `RunOutputFollower.line_arrives`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`.claude/skills/cram-live-session/scripts/live_kernel.py:L563-L568`](../../../../../../../../.claude/skills/cram-live-session/scripts/live_kernel.py#L563-L568) (6 LOC)

```python
def line_arrives(self) -> bool
```

**Explanation:** Implementation defined in source.

**Returns:** `bool` — Whether a line arrives before the wait or the silence is over.

**Implementation Details:**
- Key calls: `bool`, `self.readable.select`, `max`, `timeout.total_seconds`, `min`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within .claude (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `.claude/skills/cram-live-session/scripts/live_kernel.py:550 (RunOutputFollower.follow)`

#### `RunOutputFollower.log_next_line`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`.claude/skills/cram-live-session/scripts/live_kernel.py:L570-L585`](../../../../../../../../.claude/skills/cram-live-session/scripts/live_kernel.py#L570-L585) (16 LOC)

```python
def log_next_line(self) -> int | None
```

**Explanation:** Reads a single line from the unbuffered `tail -F` pipe (`self.output`), decodes it with replacement error handling, and logs it to stdout. Returns `RunEndExitStatus.CONNECTION_LOST` (5) on EOF, parses and returns the integer exit status when the line begins with `LogMarker.EXIT` (`"EXIT "`), or updates `self.last_output` to reset the silence watchdog and returns `None` to keep streaming.

**Returns:** `int | None` — The run's exit status if the line ends the run, or `RunEndExitStatus.CONNECTION_LOST` if the output closed; none if the run goes on.

**Implementation Details:**
- Mutates state: `self.last_output`
- Key calls: `time.monotonic`, `text.startswith`, `int`, `text.removeprefix`, `logger.info`, `line.decode(errors='replace').rstrip`, `line.decode`, `logger.warning`, `self.output.readline`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within .claude (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `.claude/skills/cram-live-session/scripts/live_kernel.py:551 (RunOutputFollower.follow)`

#### `RunOutputFollower.check_silent_kernel`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`.claude/skills/cram-live-session/scripts/live_kernel.py:L587-L608`](../../../../../../../../.claude/skills/cram-live-session/scripts/live_kernel.py#L587-L608) (22 LOC)

```python
def check_silent_kernel(self) -> int | None
```

**Explanation:** Deadlock and crash detector invoked by `RunOutputFollower.follow` whenever `line_arrives()` times out without receiving log output. Once elapsed silence reaches `self.kernel.silence`, it queries `self.kernel.process_id` via `docker top`; if missing, returns `RunEndExitStatus.KERNEL_GONE` (4), and if `self.kernel.is_sleeping(process_id=...)` reports fewer than `busy_cpu_ticks` in `busy_check_period`, logs an interrupt hint and returns `RunEndExitStatus.DEADLOCKED` (2). If the kernel is still actively computing, it resets `self.last_output` and continues following.

**Returns:** `int | None` — How following ends if the run was silent for the kernel's `LiveKernel.silence` and the kernel is gone or sleeps; none if the run goes on.

**Implementation Details:**
- Mutates state: `self.last_output`
- Key calls: `time.monotonic`, `self.kernel.is_sleeping`, `logger.warning`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within .claude (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `.claude/skills/cram-live-session/scripts/live_kernel.py:553 (RunOutputFollower.follow)`
