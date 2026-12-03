[Master Index](../../../README.md) / [Package Guide (`robokudo`)](../../README.md)

# Module `robokudo.subtree`

- **Source:** [`robokudo/src/robokudo/subtree.py`](../../../../../robokudo/src/robokudo/subtree.py) (29 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (0 active, 0 test-only, 2 unreferenced)

## Overview

Defines a standalone (currently unreferenced) `SubtreeInterface` `Protocol` declaring `name()` and `implementation() -> Behaviour`, superseded in active analysis engines by `robokudo.analysis_engine.SubtreeInterface`.

## Contents

- **Classes:** [`SubtreeInterface`](#class-subtreeinterface) (2 methods)

## Classes

### Class `SubtreeInterface`

**Source:** [`robokudo/src/robokudo/subtree.py:L9-L29`](../../../../../robokudo/src/robokudo/subtree.py#L9-L29) | **Bases:** `Protocol` | **Class references:** 0 prod, 0 test

Interface for Subtrees to implement.

This will be loaded by the RK runner. Please do NOT instantiate this class directly.
The idea is to define a subclass of this interface which is providing an
implementation of your desired behaviour tree. See
src/robokudo/descriptors/analysis_engines for examples.

#### `SubtreeInterface.name`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`robokudo/src/robokudo/subtree.py:L19-L23`](../../../../../robokudo/src/robokudo/subtree.py#L19-L23) (5 LOC)

```python
def name(self) -> str
```

**Explanation:** Return the name of this subtree.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `SubtreeInterface.implementation`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`robokudo/src/robokudo/subtree.py:L25-L29`](../../../../../robokudo/src/robokudo/subtree.py#L25-L29) (5 LOC)

```python
def implementation(self) -> Behaviour
```

**Explanation:** Return the subtree implementation.

**Returns:** `Behaviour`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
