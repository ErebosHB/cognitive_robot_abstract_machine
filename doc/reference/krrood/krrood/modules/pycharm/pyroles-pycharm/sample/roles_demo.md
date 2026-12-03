[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood`)](../../../../README.md)

# Module `krrood.plugins.pycharm.pyroles-pycharm.sample.roles_demo`

- **Source:** [`krrood/plugins/pycharm/pyroles-pycharm/sample/roles_demo.py`](../../../../../../../../krrood/plugins/pycharm/pyroles-pycharm/sample/roles_demo.py) (82 lines)
- **Package / Subpackage:** `krrood/krrood`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 6 classes, 1 top-level functions, 3 total functions/methods (3 active, 0 test-only, 0 unreferenced)

## Overview

Standalone demonstration script for the `pyroles-pycharm` PyCharm plugin (Python Role Lens), illustrating direct roles (`Teacher(Role[Person])`), transitive role inheritance (`SeniorTeacher(Teacher)`), and nested roles (`Department(Role[Teacher])`). It defines a minimal structural `Role[RoleTakerT]` dataclass with `__getattr__` delegation alongside a `demo()` entry point for interactively verifying IDE completion, type inference, and navigation.

> **Module docstring:** Demo file for the Python Role Lens plugin.

Open this in the sandbox IDE launched by `./gradlew runIde` and try:
  - typing a dot after one of the objects below to see delegated members in completion
  - hovering a delegated attribute to see its inferred type
  - Ctrl/Cmd+Click on a delegated attribute to jump to its real declaration

The plugin reads the taker type from the `Role[...]` base's generic argument, and detects
the `Role` base structurally (it defines `__getattr__`), so this works even though this
`Role` is `roles_demo.Role` rather than the krrood `Role` configured in the plugin.
The taker is held in a domain-named field, exactly as krrood roles do.

## Contents

- **Top-Level Functions:** [`demo`](#demo)
- **Classes:** [`Role`](#class-role) (1 methods), [`Entity`](#class-entity) (1 methods), [`Person`](#class-person) (0 methods), [`Teacher`](#class-teacher) (0 methods), [`SeniorTeacher`](#class-seniorteacher) (0 methods), [`Department`](#class-department) (0 methods)

## Top-Level Functions

### `demo`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`krrood/plugins/pycharm/pyroles-pycharm/sample/roles_demo.py:L64-L78`](../../../../../../../../krrood/plugins/pycharm/pyroles-pycharm/sample/roles_demo.py#L64-L78) (15 LOC)

```python
def demo() -> None
```

**Explanation:** Script entry point executed under `if __name__ == "__main__"` that constructs a direct role (`Teacher`), a transitive role subclass (`SeniorTeacher`), and a nested role (`Department(Role[Teacher])`), then prints delegated attributes and methods across each layer. Serves as a runnable smoke test and interactive sandbox for the `pyroles-pycharm` Role Lens plugin.

**Returns:** `None`

**Implementation Details:**
- Key calls: `print`, `Department`, `SeniorTeacher`, `Person`, `teacher.describe`, `Teacher`

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/plugins/pycharm/pyroles-pycharm/sample/roles_demo.py:82 (<module>)`

## Classes

### Class `Role`

**Source:** [`krrood/plugins/pycharm/pyroles-pycharm/sample/roles_demo.py:L24-L28`](../../../../../../../../krrood/plugins/pycharm/pyroles-pycharm/sample/roles_demo.py#L24-L28) | **Bases:** `Generic[RoleTakerT]` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `role_taker` | `RoleTakerT` | *(required)* |  |

#### `Role.__getattr__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/plugins/pycharm/pyroles-pycharm/sample/roles_demo.py:L27-L28`](../../../../../../../../krrood/plugins/pycharm/pyroles-pycharm/sample/roles_demo.py#L27-L28) (2 LOC)

```python
def __getattr__(self, name: str) -> Any
```

**Explanation:** Delegates lookup of any attribute not defined directly on the sample `Role` instance to its wrapped `self.role_taker` via `getattr(self.role_taker, name)`. This mirrors `krrood`'s Role pattern structurally so the `pyroles-pycharm` IDE plugin can demonstrate delegated attribute completion, type inference, and go-to-declaration on the demo classes.

**Parameters:**
- `name`: `str`

**Returns:** `Any`

**Implementation Details:**
- Key calls: `getattr`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `Entity`

**Source:** [`krrood/plugins/pycharm/pyroles-pycharm/sample/roles_demo.py:L33-L37`](../../../../../../../../krrood/plugins/pycharm/pyroles-pycharm/sample/roles_demo.py#L33-L37) | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `id` | `int` | *(required)* |  |

#### `Entity.describe`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/plugins/pycharm/pyroles-pycharm/sample/roles_demo.py:L36-L37`](../../../../../../../../krrood/plugins/pycharm/pyroles-pycharm/sample/roles_demo.py#L36-L37) (2 LOC)

```python
def describe(self) -> str
```

**Explanation:** Formats a brief diagnostic tag string `"<ClassName id>"` using `type(self).__name__` and `self.id`. In `roles_demo.py`, it is invoked through a `Teacher(Role[Person])` instance to demonstrate method inheritance from the role taker's superclass (`Entity`) across role delegation.

**Returns:** `str`

**Implementation Details:**
- Key calls: `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/plugins/pycharm/pyroles-pycharm/sample/roles_demo.py:69 (demo)`

### Class `Person`

**Source:** [`krrood/plugins/pycharm/pyroles-pycharm/sample/roles_demo.py:L41-L43`](../../../../../../../../krrood/plugins/pycharm/pyroles-pycharm/sample/roles_demo.py#L41-L43) | **Bases:** `Entity` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `str` | *(required)* |  |
| `age` | `int` | *(required)* |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Teacher`

**Source:** [`krrood/plugins/pycharm/pyroles-pycharm/sample/roles_demo.py:L48-L49`](../../../../../../../../krrood/plugins/pycharm/pyroles-pycharm/sample/roles_demo.py#L48-L49) | **Bases:** `Role[Person]` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `courses` | `list[str]` | `field(default_factory=list)` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SeniorTeacher`

**Source:** [`krrood/plugins/pycharm/pyroles-pycharm/sample/roles_demo.py:L54-L55`](../../../../../../../../krrood/plugins/pycharm/pyroles-pycharm/sample/roles_demo.py#L54-L55) | **Bases:** `Teacher` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `tenure_years` | `int` | `0` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Department`

**Source:** [`krrood/plugins/pycharm/pyroles-pycharm/sample/roles_demo.py:L60-L61`](../../../../../../../../krrood/plugins/pycharm/pyroles-pycharm/sample/roles_demo.py#L60-L61) | **Bases:** `Role[Teacher]` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `budget` | `float` | `0.0` |  |

*No methods defined directly on this class (pure data/enum/marker class).*
