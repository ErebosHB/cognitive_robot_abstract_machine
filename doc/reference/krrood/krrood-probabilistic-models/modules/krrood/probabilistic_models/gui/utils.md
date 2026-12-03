[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../README.md)

# Module `krrood.probabilistic_models.gui.utils`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/utils.py`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/utils.py) (72 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 0 classes, 9 top-level functions, 9 total functions/methods (7 active, 0 test-only, 2 unreferenced)

## Overview

Provides qt-material theme lookup utilities (`get_theme_color`, `get_primary_color`, `get_primary_light_color`, `get_secondary_color`, `get_secondary_dark_color`, `get_secondary_light_color`, `get_primary_text_color`, `get_secondary_text_color`, and `is_dark_theme`) that read `QTMATERIAL_*` environment variables with hex defaults so charts and custom sliders match the active GUI stylesheet.

## Contents

- **Top-Level Functions:** [`get_theme_color`](#get_theme_color), [`get_primary_color`](#get_primary_color), [`get_primary_light_color`](#get_primary_light_color), [`get_secondary_color`](#get_secondary_color), [`get_secondary_dark_color`](#get_secondary_dark_color), [`get_secondary_light_color`](#get_secondary_light_color), [`get_primary_text_color`](#get_primary_text_color), [`get_secondary_text_color`](#get_secondary_text_color), [`is_dark_theme`](#is_dark_theme)

## Top-Level Functions

### `get_theme_color`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/utils.py:L6-L15`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/utils.py#L6-L15) (10 LOC)

```python
def get_theme_color(name: str, default: str) -> str
```

**Explanation:** Gets a color from the qt-material theme environment variables.

**Parameters:**
- `name`: `str` — The variable name (e.g. 'primaryColor', 'secondaryColor').
- `default`: `str` — The fallback color if the theme variable is not set.

**Returns:** `str` — The hex color string.

**Implementation Details:**
- Key calls: `os.environ.get`, `name.upper`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (7 sites) (cross-pkg: 0, intra-pkg: 7, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/utils.py:22 (get_primary_color)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/utils.py:29 (get_primary_light_color)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/utils.py:36 (get_secondary_color)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/utils.py:43 (get_secondary_dark_color)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/utils.py:50 (get_secondary_light_color)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/utils.py:57 (get_primary_text_color)` (+1 more)

### `get_primary_color`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/utils.py:L18-L22`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/utils.py#L18-L22) (5 LOC)

```python
def get_primary_color(default: str='#1de9b6') -> str
```

**Explanation:** Gets the primary theme color.

**Parameters:**
- `default`: `str` = `'#1de9b6'`

**Returns:** `str` — Returns `get_theme_color('primaryColor', default)`.

**Implementation Details:**
- Key calls: `get_theme_color`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/plotting.py:171 (ProbabilisticModelPlotWidget.plot_1d_symbolic)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/plotting.py:324 (ProbabilisticModelPlotWidget.plot_1d_numeric)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py:129 (NumericIntervalWidget.init_ui)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py:319 (VariableConstraintWidget.init_ui)`

### `get_primary_light_color`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/utils.py:L25-L29`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/utils.py#L25-L29) (5 LOC)

```python
def get_primary_light_color(default: str='#6effe8') -> str
```

**Explanation:** Gets the primary light theme color.

**Parameters:**
- `default`: `str` = `'#6effe8'`

**Returns:** `str` — Returns `get_theme_color('primaryLightColor', default)`.

**Implementation Details:**
- Key calls: `get_theme_color`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/plotting.py:325 (ProbabilisticModelPlotWidget.plot_1d_numeric)`

### `get_secondary_color`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/utils.py:L32-L36`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/utils.py#L32-L36) (5 LOC)

```python
def get_secondary_color(default: str='#232629') -> str
```

**Explanation:** Gets the secondary theme color.

**Parameters:**
- `default`: `str` = `'#232629'`

**Returns:** `str` — Returns `get_theme_color('secondaryColor', default)`.

**Implementation Details:**
- Key calls: `get_theme_color`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `get_secondary_dark_color`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/utils.py:L39-L43`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/utils.py#L39-L43) (5 LOC)

```python
def get_secondary_dark_color(default: str='#31363b') -> str
```

**Explanation:** Gets the secondary dark theme color.

**Parameters:**
- `default`: `str` = `'#31363b'`

**Returns:** `str` — Returns `get_theme_color('secondaryDarkColor', default)`.

**Implementation Details:**
- Key calls: `get_theme_color`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py:320 (VariableConstraintWidget.init_ui)`

### `get_secondary_light_color`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/utils.py:L46-L50`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/utils.py#L46-L50) (5 LOC)

```python
def get_secondary_light_color(default: str='#4f5b62') -> str
```

**Explanation:** Gets the secondary light theme color.

**Parameters:**
- `default`: `str` = `'#4f5b62'`

**Returns:** `str` — Returns `get_theme_color('secondaryLightColor', default)`.

**Implementation Details:**
- Key calls: `get_theme_color`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py:130 (NumericIntervalWidget.init_ui)`

### `get_primary_text_color`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/utils.py:L53-L57`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/utils.py#L53-L57) (5 LOC)

```python
def get_primary_text_color(default: str='#ffffff') -> str
```

**Explanation:** Gets the primary text theme color.

**Parameters:**
- `default`: `str` = `'#ffffff'`

**Returns:** `str` — Returns `get_theme_color('primaryTextColor', default)`.

**Implementation Details:**
- Key calls: `get_theme_color`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/plotting.py:326 (ProbabilisticModelPlotWidget.plot_1d_numeric)`

### `get_secondary_text_color`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/utils.py:L60-L64`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/utils.py#L60-L64) (5 LOC)

```python
def get_secondary_text_color(default: str='#ffffff') -> str
```

**Explanation:** Gets the secondary text theme color.

**Parameters:**
- `default`: `str` = `'#ffffff'`

**Returns:** `str` — Returns `get_theme_color('secondaryTextColor', default)`.

**Implementation Details:**
- Key calls: `get_theme_color`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `is_dark_theme`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/utils.py:L67-L72`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/utils.py#L67-L72) (6 LOC)

```python
def is_dark_theme() -> bool
```

**Explanation:** Checks if the current theme is a dark theme.

**Returns:** `bool` — Returns `'dark' in theme.lower()`.

**Implementation Details:**
- Key calls: `theme.lower`, `os.environ.get`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/plotting.py:153 (ProbabilisticModelPlotWidget.plot_1d_symbolic)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/plotting.py:206 (ProbabilisticModelPlotWidget.plot_1d_numeric)`
