[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-rdr`)](../../../../README.md)

# Module `krrood.ripple_down_rules.datastructures.enums`

- **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/enums.py`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/enums.py) (172 lines)
- **Package / Subpackage:** `krrood/krrood-rdr`
- **Definitions:** 8 classes, 0 top-level functions, 7 total functions/methods (4 active, 0 test-only, 3 unreferenced)

## Overview

Centralizes the enumerations governing RDR behavior, UI interaction, and graph semantics: `InferMode` (`Auto`, `Always`, `Never`), `ExitStatus`, `Editor` (`Pycharm`, `Code`, `CodeServer`), `Category` and `Stop` (for MCRDR stopping rules), `PromptFor` (`Conditions`, `Conclusion`, `Affirmation`), `MCRDRMode` (`StopOnly`, `StopPlusRule`, `StopPlusRuleCombined`), and `RDREdge` (`Refinement`, `Alternative`, `Next`, `Filter`, `Empty`).

## Contents

- **Classes:** [`InferMode`](#class-infermode) (0 methods), [`ExitStatus`](#class-exitstatus) (0 methods), [`Editor`](#class-editor) (1 methods), [`Category`](#class-category) (3 methods), [`Stop`](#class-stop) (0 methods), [`PromptFor`](#class-promptfor) (2 methods), [`MCRDRMode`](#class-mcrdrmode) (0 methods), [`RDREdge`](#class-rdredge) (1 methods)

## Classes

### Class `InferMode`

**Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/enums.py:L6-L22`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/enums.py#L6-L22) | **Bases:** `Enum` | **Class references:** 0 prod, 0 test

The infer mode of a predicate, whether to infer new relations or retrieve current relations.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ExitStatus`

**Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/enums.py:L25-L37`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/enums.py#L25-L37) | **Bases:** `Enum` | **Class references:** 0 prod, 0 test

Describes the status at exit of the user interface.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Editor`

**Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/enums.py:L40-L68`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/enums.py#L40-L68) | **Bases:** `str`, `Enum` | **Class references:** 8 prod, 0 test

The editor that is used to edit the rules.

#### `Editor.from_str`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/enums.py:L59-L68`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/enums.py#L59-L68) (10 LOC)

```python
@classmethod
def from_str(cls, *, editor: str) -> Editor
```

**Explanation:** Convert a string value to an Editor enum.

**Parameters:**
- `editor`: `str` — The string that represents the editor name.

**Returns:** `Editor` — The Editor enum.

**Implementation Details:**
- Key calls: `ValueError`
- Raises: `ValueError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py:40 (detect_available_editor)`
- Test references: `test/krrood_test/test_ripple_down_rules/datasets.py:163 (load_zoo_dataset)`

### Class `Category`

**Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/enums.py:L71-L82`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/enums.py#L71-L82) | **Bases:** `str`, `Enum` | **Class references:** 1 prod, 13 test

#### `Category.from_str`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/enums.py:L73-L74`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/enums.py#L73-L74) (2 LOC)

```python
@classmethod
def from_str(cls, *, value: str) -> Category
```

**Explanation:** Looks up a `Category` enum member by its attribute name string via `getattr(cls, value)`.

**Parameters:**
- `value`: `str`

**Returns:** `Category`

**Implementation Details:**
- Key calls: `getattr`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/enums.py:78 (Category.from_strs)`
- Test references: `test/krrood_test/test_ripple_down_rules/datasets.py:163 (load_zoo_dataset)`

#### `Category.from_strs`

- **Kind:** `classmethod` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/enums.py:L77-L78`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/enums.py#L77-L78) (2 LOC)

```python
@classmethod
def from_strs(cls, *, values: list[str]) -> list[Category]
```

**Explanation:** Converts a list of member-name strings into a list of `Category` enum members by invoking `cls.from_str` on each item. Currently unreferenced in production code.

**Parameters:**
- `values`: `list[str]`

**Returns:** `list[Category]`

**Implementation Details:**
- Key calls: `cls.from_str`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Category.as_dict`

- **Kind:** `property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/enums.py:L81-L82`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/enums.py#L81-L82) (2 LOC)

```python
@property
def as_dict(self)
```

**Explanation:** Property returning a single-entry dictionary `{self.__class__.__name__.lower(): self.value}` mapping the lowercase enum class name to the member's string value. Currently unreferenced.

**Implementation Details:**
- Key calls: `self.__class__.__name__.lower`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `Stop`

**Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/enums.py:L85-L91`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/enums.py#L85-L91) | **Bases:** `Category` | **Class references:** 2 prod, 0 test

A stop category is a special category that represents the stopping of the classification to prevent a wrong
conclusion from being made.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PromptFor`

**Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/enums.py:L94-L116`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/enums.py#L94-L116) | **Bases:** `Enum` | **Class references:** 31 prod, 13 test

The reason of the prompt. (e.g. get conditions, conclusions, or affirmation).

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `Conditions` | `str` | `'conditions'` | Prompt for rule conditions about a case. |
| `Conclusion` | `str` | `'value'` | Prompt for rule conclusion about a case. |
| `Affirmation` | `str` | `'affirmation'` | Prompt for rule conclusion affirmation about a case. |

#### `PromptFor.__str__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/enums.py:L112-L113`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/enums.py#L112-L113) (2 LOC)

```python
def __str__(self)
```

**Explanation:** Returns the enum member's `self.name` (`'Conditions'`, `'Conclusion'`, or `'Affirmation'`) for readable prompt diagnostics.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/enums.py:116 (PromptFor.__repr__)`

#### `PromptFor.__repr__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/enums.py:L115-L116`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/enums.py#L115-L116) (2 LOC)

```python
def __repr__(self)
```

**Explanation:** Delegates `repr(prompt_for)` directly to `self.__str__()`.

**Implementation Details:**
- Key calls: `self.__str__`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `MCRDRMode`

**Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/enums.py:L119-L137`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/enums.py#L119-L137) | **Bases:** `Enum` | **Class references:** 6 prod, 3 test

The modes of the MultiClassRDR.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `RDREdge`

**Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/enums.py:L140-L172`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/enums.py#L140-L172) | **Bases:** `Enum` | **Class references:** 35 prod, 0 test

#### `RDREdge.from_value`

- **Kind:** `classmethod` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/enums.py:L163-L172`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/enums.py#L163-L172) (10 LOC)

```python
@classmethod
def from_value(cls, *, value: str) -> RDREdge
```

**Explanation:** Convert a string value to an RDREdge enum.

**Parameters:**
- `value`: `str` — The string that represents the edge type.

**Returns:** `RDREdge` — The RDREdge enum.

**Implementation Details:**
- Key calls: `ValueError`
- Raises: `ValueError`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
