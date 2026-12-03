[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.adapters.part_finding.command_line`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/command_line.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/command_line.py) (145 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 2 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Provides the `semantic-digital-twin-part-finding-server` CLI entry point (`PartFindingCommandLine.run`) and `CommandLineOption` enum to configure model, quantization, device, port, and cache directory and launch `PartFindingServer`.

> **Module docstring:** Starting a part finding server from the command line, as ``semantic-digital-twin-part-
finding-server`. Needs the `vision`` extra.

Without options it serves the locator that found the most handles in the handle finder
benchmark: Qwen3-VL-8B boxes masked by SAM 2.1, on the GPU.

## Contents

- **Classes:** [`CommandLineOption`](#class-commandlineoption) (0 methods), [`PartFindingCommandLine`](#class-partfindingcommandline) (2 methods)

## Classes

### Class `CommandLineOption`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/command_line.py:L34-L62`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/command_line.py#L34-L62) | **Bases:** `StrEnum` | **Class references:** 5 prod, 0 test

The options of `semantic-digital-twin-part-finding-server`.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PartFindingCommandLine`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/command_line.py:L66-L145`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/command_line.py#L66-L145) | **Decorators:** `@dataclass` | **Class references:** 0 prod, 0 test

The settings of a part finding server started from the command line.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `model` | `QwenModel` | `QwenModel.QWEN3_VL_8B` | The size of Qwen3-VL that puts boxes around the parts. |
| `quantization` | `Quantization` | `Quantization.NONE` | How the weights of Qwen3-VL are stored. |
| `device` | `Device` | `Device.CUDA` | Where the models run. |
| `port` | `int` | `8790` | The port the server listens on. |
| `cache` | `Path` | `field(default_factory=lambda: create_cache_dir('part_finding'))` | Where the server keeps its answers. |

#### `PartFindingCommandLine.run`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/command_line.py:L97-L128`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/command_line.py#L97-L128) (32 LOC)

```python
@classmethod
def run(cls) -> None
```

**Explanation:** CLI entry point (`semantic-digital-twin-part-finding-server`) that parses `--model`, `--quantization`, `--device`, `--port`, and `--cache` arguments via `argparse`, constructs a `PartFindingCommandLine` settings instance, configures info-level logging, and runs `settings.server().serve_forever()`.

**Contract (Docstring):** Read the settings from the command line and answer requests until the process is
stopped.

**Returns:** `None`

**Implementation Details:**
- Key calls: `settings.server().serve_forever`, `settings.server`, `logging.basicConfig`, `cls`, `Quantization`, `Device`, `parser.parse_args`, `parser.add_argument`, `list`, `argparse.ArgumentParser`

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — CLI entry point in pyproject.toml (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `PartFindingCommandLine.server`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/command_line.py:L130-L145`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/command_line.py#L130-L145) (16 LOC)

```python
def server(self) -> PartFindingServer
```

**Explanation:** Implementation defined in source.

**Returns:** `PartFindingServer` — A server with these settings, listening but not answering yet.

**Implementation Details:**
- Key calls: `PartFindingServer`, `VisionLanguagePartLocator`, `QwenBoxDetector`, `Sam2BoxSegmenter`, `PartFindingCache`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/command_line.py:128 (PartFindingCommandLine.run)`
