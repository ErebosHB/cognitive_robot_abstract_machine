[Master Index](../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../README.md)

# Module `krrood.krrood-probabilistic-models.scripts.start_gui`

- **Source:** [`krrood/krrood-probabilistic-models/scripts/start_gui.py`](../../../../../../krrood/krrood-probabilistic-models/scripts/start_gui.py) (38 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 0 classes, 1 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Executable entry-point script that launches the interactive PySide6 Probabilistic Model GUI via `GUIFactory` with the `dark_amber.xml` theme. It deserializes a `ProbabilisticCircuit` from JSON via `ProbabilisticCircuit.from_json` (note that `main` currently overrides `model_path` with a hardcoded local scratch path) and invokes `factory.start_gui()`.

> **Module docstring:** Start the GUI that queries a probabilistic model loaded from a JSON file.

## Contents

- **Top-Level Functions:** [`main`](#main)

## Top-Level Functions

### `main`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`krrood/krrood-probabilistic-models/scripts/start_gui.py:L19-L34`](../../../../../../krrood/krrood-probabilistic-models/scripts/start_gui.py#L19-L34) (16 LOC)

```python
def main(model_path: str=None)
```

**Explanation:** Entry-point function for launching the desktop Probabilistic Model GUI. Although it accepts an optional `model_path` string argument, line 25 currently overwrites `model_path` with a hardcoded local PyCharm scratch path (`model.pm`), opens and parses it as JSON into a `ProbabilisticCircuit` via `ProbabilisticCircuit.from_json`, and then instantiates `GUIFactory(model=model, theme="dark_amber.xml")` and calls `factory.start_gui()`.

**Contract (Docstring):** Main entry point for starting the Probabilistic Model GUI.

**Parameters:**
- `model_path`: `str` = `None` — The path to the model to display in the GUI.

**Implementation Details:**
- Key calls: `factory.start_gui`, `GUIFactory`, `open`, `ProbabilisticCircuit.from_json`, `json.load`

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/scripts/start_gui.py:38 (<module>)`
