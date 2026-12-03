[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.utils.logging_configuration`

- **Source:** [`robokudo/src/robokudo/utils/logging_configuration.py`](../../../../../../robokudo/src/robokudo/utils/logging_configuration.py) (130 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 1 top-level functions, 4 total functions/methods (3 active, 1 test-only, 0 unreferenced)

## Overview

Implements `DynamicCompactFormatter` (dynamically truncating `<filename>/<funcName>:<lineno>` to fixed column width) and `configure_logging`, which configures Python stdout logging alongside ROS 2 and loads per-logger severity levels from a YAML configuration file.

> **Module docstring:** Logging configuration utilities for Robokudo.

This module provides functionality for configuring Python logging in a ROS environment.
It handles:

* Logger configuration from YAML files
* ROS-Python logging integration
* Custom log formatting
* Per-module log level control

> **Note:**
   ROS normally disables Python's default logging system. This module provides
   a workaround to enable proper Python logging alongside ROS logging.

## Contents

- **Top-Level Functions:** [`configure_logging`](#configure_logging)
- **Classes:** [`DynamicCompactFormatter`](#class-dynamiccompactformatter) (3 methods)

## Top-Level Functions

### `configure_logging`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/logging_configuration.py:L91-L130`](../../../../../../robokudo/src/robokudo/utils/logging_configuration.py#L91-L130) (40 LOC)

```python
def configure_logging(logging_config_file_name: str) -> None
```

**Explanation:** Configures Python's root logger for RoboKudo executables alongside ROS 2 logging. Attaches a `StreamHandler(sys.stdout)` equipped with `DynamicCompactFormatter` (`%(name)-28s %(levelname)-8s %(asctime)-24s %(filename_line)-50s %(message)s`), then parses the YAML file at `logging_config_file_name` via `yaml.safe_load` and applies each configured logger's level via `getLogger(logger_name).setLevel(level)`.

**Contract (Docstring):** Configure Python logging system with ROS integration.

Sets up Python logging with:

* Console output to stdout
* Custom formatter for detailed log messages
* Per-module log levels from YAML config
* ROS logging integration

The YAML config file should map logger names to logging levels:

.. code-block:: yaml

    logger_name1: INFO
    logger_name2: DEBUG
    ...

> **Note:**
   This is needed because ROS disables standard Python logging.
   See: https://github.com/ros/ros_comm/issues/1384

**Parameters:**
- `logging_config_file_name`: `str` — Path to YAML config file

**Returns:** `None`

**Implementation Details:**
- Key calls: `open`, `yaml.safe_load`, `logging_config.items`, `getLogger(logger_name).setLevel`, `getLogger`, `getLogger().addHandler`, `console.setFormatter`, `DynamicCompactFormatter`, `StreamHandler`
- Raises: `FileNotFoundError` (If config file not found); `yaml.YAMLError` (If config file has invalid format)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/scripts/main.py:136 (main)`
- Test references: `test/robokudo_test/test_utils_logging_configuration.py:116 (TestUtilsLoggingConfiguration.test_configure_logging)`

## Classes

### Class `DynamicCompactFormatter`

**Source:** [`robokudo/src/robokudo/utils/logging_configuration.py:L25-L88`](../../../../../../robokudo/src/robokudo/utils/logging_configuration.py#L25-L88) | **Bases:** `Formatter` | **Class references:** 1 prod, 7 test

Extended `logging.Formatter` that supports dynamic truncation of filenames.

#### `DynamicCompactFormatter.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`robokudo/src/robokudo/utils/logging_configuration.py:L30-L39`](../../../../../../robokudo/src/robokudo/utils/logging_configuration.py#L30-L39) (10 LOC)

```python
def __init__(self, fmt: str=None, datefmt: str=None, style: str='%')
```

**Explanation:** Initialize formatter with custom format string.

**Parameters:**
- `fmt`: `str` = `None` — Format string used to determine line truncation
- `datefmt`: `str` = `None` — Date format string passed to `super().__init__()`
- `style`: `str` = `'%'` — Format style passed to `super().__init__()`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `self._parse_field_width`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `DynamicCompactFormatter._parse_field_width`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/logging_configuration.py:L41-L50`](../../../../../../robokudo/src/robokudo/utils/logging_configuration.py#L41-L50) (10 LOC)

```python
def _parse_field_width(self) -> None
```

**Explanation:** Parse format string to find filename_line width.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.max_file_line_width`
- Key calls: `int`, `match.group`, `re.search`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/utils/logging_configuration.py:39 (DynamicCompactFormatter.__init__)`

#### `DynamicCompactFormatter.format`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`robokudo/src/robokudo/utils/logging_configuration.py:L52-L88`](../../../../../../robokudo/src/robokudo/utils/logging_configuration.py#L52-L88) (37 LOC)

```python
def format(self, record: LogRecord) -> str
```

**Explanation:** Custom `logging.Formatter.format` implementation that produces a fixed-width `record.filename_line` field (`<filename>/<funcName>:<lineno>`) dynamically truncated to fit `self.max_file_line_width`. When the formatted location string exceeds the column budget, progressively shortens `filename` with `...`, then `funcName`, and finally falls back to `...:<lineno>`, left-justifying the result before delegating to `super().format(record)`.

**Contract (Docstring):** Format the given log record according to the formatter's format string.

**Parameters:**
- `record`: `LogRecord` — Log record to format

**Returns:** `str` — Formatted log message as a string

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().format`, `super`, `file_line.ljust`, `len`, `os.path.basename`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (4 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Test references: `test/robokudo_test/test_utils_logging_configuration.py:45 (TestUtilsLoggingConfiguration.test_dynamic_compact_formatter_default_fmt)`, `test/robokudo_test/test_utils_logging_configuration.py:60 (TestUtilsLoggingConfiguration.test_dynamic_compact_formatter_truncate_file_and_method)`, `test/robokudo_test/test_utils_logging_configuration.py:75 (TestUtilsLoggingConfiguration.test_dynamic_compact_formatter_truncate_file)`, `test/robokudo_test/test_utils_logging_configuration.py:90 (TestUtilsLoggingConfiguration.test_dynamic_compact_formatter_truncate_fallback)`
