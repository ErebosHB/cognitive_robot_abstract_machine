[Master Index](../../../README.md) / [Package Guide (`root`)](../../README.md)

# Module `cognitive_robot_abstract_machine.orm_generation`

- **Source:** [`cognitive_robot_abstract_machine/orm_generation.py`](../../../../../cognitive_robot_abstract_machine/orm_generation.py) (119 lines)
- **Package / Subpackage:** `root/cognitive_robot_abstract_machine`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 1 classes, 3 top-level functions, 5 total functions/methods (5 active, 0 test-only, 0 unreferenced)

## Overview

Single-interpreter batch runner for ORMatic interface generators, launched by `WorkspaceOrmInterfaces` as `python -P -m cognitive_robot_abstract_machine.orm_generation <generator>...`. Because CRAM packages form a deep import stack, running all `generate_orm.py` scripts sequentially inside one Python process via `runpy.run_path` pays shared package import costs only once while isolating each script's working directory (`contextlib.chdir`) and root logger configuration (`restored_root_logging`), invalidating `importlib` caches after each write so downstream generators can import newly generated `ormatic_interface.py` files, and emitting `GeneratorStarted` sentinel lines (`cram-orm-generator-started <pkg>`) when `krrood` progress reporting is enabled.

> **Module docstring:** Running the ORM interface generators of a checkout, one after another in one
interpreter.

Every generator imports the packages it maps, and the packages of this repository build
on one another, so a generator started on its own re-imports what the previous one
already imported. Running them here pays for each import once.

Started as `python -P -m cognitive_robot_abstract_machine.orm_generation <generator>...`
by `cognitive_robot_abstract_machine.orm_interfaces`, which reads the reports below
back from this run's output.

## Contents

- **Top-Level Functions:** [`restored_root_logging`](#restored_root_logging), [`run_generator`](#run_generator), [`main`](#main)
- **Classes:** [`GeneratorStarted`](#class-generatorstarted) (2 methods)

## Top-Level Functions

### `restored_root_logging`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cognitive_robot_abstract_machine/orm_generation.py:L72-L85`](../../../../../cognitive_robot_abstract_machine/orm_generation.py#L72-L85) (14 LOC)

```python
@contextmanager
def restored_root_logging() -> Iterator[None]
```

**Explanation:** Context manager that snapshots `logging.getLogger()`'s current handler list and log level before executing a package's `generate_orm.py` and restores both afterward. Prevents an early ORM generator that increases global logging verbosity or installs handlers from leaking its logging configuration into subsequent generators running inside the same shared Python interpreter.

**Contract (Docstring):** Undo what the enclosed code configures on the root logger.

A generator raises the verbosity of the code it drives for its own run; sharing an
interpreter would otherwise apply the first one's configuration to all the following
ones.

**Returns:** `Iterator[None]`

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `root_logger.setLevel`, `list`, `logging.getLogger`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within root (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cognitive_robot_abstract_machine/orm_generation.py:96 (run_generator)`

### `run_generator`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cognitive_robot_abstract_machine/orm_generation.py:L88-L100`](../../../../../cognitive_robot_abstract_machine/orm_generation.py#L88-L100) (13 LOC)

```python
def run_generator(generator: Path) -> None
```

**Explanation:** Executes a single package's `generate_orm.py` script in-process via `runpy.run_path(..., run_name="__main__")` while isolating its working directory (`contextlib.chdir(generator.parent)`) and root logging state (`restored_root_logging`). When `krrood`'s progress reporting is enabled (`is_progress_wanted()`), emits a flushed `GeneratorStarted` sentinel line beforehand so `GenerationOutput` can advance the progress bar, and calls `importlib.invalidate_caches()` afterward so downstream generators immediately see the newly written `ormatic_interface.py` file.

**Contract (Docstring):** Run one package's generator, and let the ones after it read what it wrote.

**Parameters:**
- `generator`: `Path` — The package's `generate_orm.py`.

**Returns:** `None`

**Implementation Details:**
- Key calls: `importlib.invalidate_caches`, `chdir`, `restored_root_logging`, `runpy.run_path`, `str`, `is_progress_wanted`, `print`, `GeneratorStarted(generator.parents[1].name).to_line`, `GeneratorStarted`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within root (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cognitive_robot_abstract_machine/orm_generation.py:115 (main)`

### `main`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`cognitive_robot_abstract_machine/orm_generation.py:L103-L115`](../../../../../cognitive_robot_abstract_machine/orm_generation.py#L103-L115) (13 LOC)

```python
def main() -> None
```

**Explanation:** Subprocess CLI entry point invoked as `python -P -m cognitive_robot_abstract_machine.orm_generation <generator>...` by `WorkspaceOrmInterfaces.command`. Parses one or more positional `generate_orm.py` file paths (already ordered topologically by the caller) and sequentially invokes `run_generator` on each path within a single Python interpreter so shared CRAM package imports are loaded once while root logging and working directories remain isolated per generator.

**Contract (Docstring):** Run every generator named on the command line, in the order given.

**Returns:** `None`

**Implementation Details:**
- Key calls: `parser.parse_args`, `run_generator`, `parser.add_argument`, `argparse.ArgumentParser`

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cognitive_robot_abstract_machine/orm_generation.py:119 (<module>)`

## Classes

### Class `GeneratorStarted`

**Source:** [`cognitive_robot_abstract_machine/orm_generation.py:L37-L65`](../../../../../cognitive_robot_abstract_machine/orm_generation.py#L37-L65) | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

The generator of one package, about to run.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `package_name` | `str` | *(required)* | Name of the package whose interface is being generated. |

#### `GeneratorStarted.from_line`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cognitive_robot_abstract_machine/orm_generation.py:L48-L57`](../../../../../cognitive_robot_abstract_machine/orm_generation.py#L48-L57) (10 LOC)

```python
@classmethod
def from_line(cls, line: str) -> GeneratorStarted | None
```

**Explanation:** Classmethod parser that inspects a single line emitted by the `orm_generation` subprocess to detect generator-transition markers. If `line` starts with `LINE_PREFIX` (`"cram-orm-generator-started "`), it strips the prefix and surrounding whitespace to return a `GeneratorStarted(package_name=...)` instance; otherwise it returns `None`. Called by `GenerationOutput.read` in `orm_interfaces.py` to advance the `BuildProgress` bar from one package's ORM interface to the next.

**Contract (Docstring):** Read a report back from a line of this run's output.

**Parameters:**
- `line`: `str` — One line of output, of any kind.

**Returns:** `GeneratorStarted | None` — The report the line carries, or nothing when it carries none.

**Implementation Details:**
- Key calls: `cls`, `line[len(LINE_PREFIX):].strip`, `len`, `line.startswith`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `cognitive_robot_abstract_machine/orm_interfaces.py:341 (GenerationOutput.read)`

#### `GeneratorStarted.to_line`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cognitive_robot_abstract_machine/orm_generation.py:L59-L65`](../../../../../cognitive_robot_abstract_machine/orm_generation.py#L59-L65) (7 LOC)

```python
def to_line(self) -> str
```

**Explanation:** Render this report as one line of output.

**Returns:** `str` — The line, without its terminating line break.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within root (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cognitive_robot_abstract_machine/orm_generation.py:95 (run_generator)`
