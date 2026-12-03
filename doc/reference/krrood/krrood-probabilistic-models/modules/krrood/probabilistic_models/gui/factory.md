[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../README.md)

# Module `krrood.probabilistic_models.gui.factory`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/factory.py`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/factory.py) (51 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 1 classes, 0 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Implements `GUIFactory`, which bootstraps the desktop PySide6 application by configuring Qt WebEngine sandbox/OpenGL context flags, applying a `qt_material` theme stylesheet (defaulting to `dark_amber.xml`), instantiating `MainWindow(model=self.model)`, and running the Qt event loop.

> **Module docstring:** Creation of the widgets of the model GUI.

## Contents

- **Classes:** [`GUIFactory`](#class-guifactory) (1 methods)

## Classes

### Class `GUIFactory`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/factory.py:L20-L51`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/factory.py#L20-L51) | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

Factory for creating and starting the Probabilistic Model GUI.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `model` | `ProbabilisticModel \| None` | `None` | The probabilistic model to display. |
| `theme` | `str` | `'dark_amber.xml'` | The qt-material theme to apply. |

#### `GUIFactory.start_gui`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/factory.py:L35-L51`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/factory.py#L35-L51) (17 LOC)

```python
def start_gui(self) -> None
```

**Explanation:** Starts the GUI with the given model and theme.

**Returns:** `None`

**Implementation Details:**
- Key calls: `sys.exit`, `app.exec`, `window.show`, `MainWindow`, `apply_stylesheet`, `QApplication`, `QApplication.setAttribute`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/scripts/start_gui.py:34 (main)`
