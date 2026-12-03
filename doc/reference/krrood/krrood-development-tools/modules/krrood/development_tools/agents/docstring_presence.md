[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-development-tools`)](../../../../README.md)

# Module `krrood.development_tools.agents.docstring_presence`

- **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/docstring_presence.py`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/docstring_presence.py) (169 lines)
- **Package / Subpackage:** `krrood/krrood-development-tools`
- **Definitions:** 2 classes, 0 top-level functions, 6 total functions/methods (6 active, 0 test-only, 0 unreferenced)

## Overview

Implements `MissingDocstringChecker` and `DocumentedKind` to verify that every module, class, function, and annotated class field carries a docstring (placed directly beneath each `AnnAssign` field). Uses `ImportedModule` to exempt concrete methods that implement an abstract method defined on an `ABCMeta` base class.

> **Module docstring:** Finds modules, classes, functions and fields that have no docstring.

## Contents

- **Classes:** [`DocumentedKind`](#class-documentedkind) (0 methods), [`MissingDocstringChecker`](#class-missingdocstringchecker) (6 methods)

## Classes

### Class `DocumentedKind`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/docstring_presence.py:L19-L32`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/docstring_presence.py#L19-L32) | **Bases:** `StrEnum` | **Class references:** 5 prod, 0 test

The kinds of code that carry a docstring.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MissingDocstringChecker`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/docstring_presence.py:L39-L169`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/docstring_presence.py#L39-L169) | **Bases:** `CodeRuleChecker` | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 2 prod, 2 test

Finds undocumented code; a method implementing an abstract method
inherits its base's docstring and needs none of its own.

#### `MissingDocstringChecker.violations`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/docstring_presence.py:L44-L55`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/docstring_presence.py#L44-L55) (12 LOC)

```python
@override
def violations(self, *, path: Path) -> Iterator[CodeRuleViolation]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `path`: `Path` — A Python source file.

**Returns:** `Iterator[CodeRuleViolation]` — Every place in it that breaks the rule.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `self.undocumented_definitions`, `ImportedModule`, `ast.get_docstring`, `self.violation`, `ast.parse`, `path.read_text`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.development_tools.agents.checker.CodeRuleChecker.violations) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.development_tools.agents.checker.CodeRuleChecker.violations`
- Test references: `test/krrood_test/test_development_tools/test_docstring_presence.py:29 (undocumented_first_lines)`

#### `MissingDocstringChecker.undocumented_definitions`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/docstring_presence.py:L57-L105`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/docstring_presence.py#L57-L105) (49 LOC)

```python
def undocumented_definitions(self, *, path: Path, parent: ast.AST, scope: tuple[str, ...] | None, imported: ImportedModule) -> Iterator[CodeRuleViolation]
```

**Explanation:** Recursively walks child AST nodes under `parent` tracking enclosing class `scope` (resetting to `None` inside functions where runtime class lookup is impossible). For each `ast.ClassDef`, checks field docstrings via `undocumented_fields()`, flags missing class docstrings, and recurses; for each function/async function, flags missing docstrings unless `is_exempt_method()` determines it implements an abstract base method or belongs to an unimportable class.

**Parameters:**
- `path`: `Path`
- `parent`: `ast.AST` — A node whose descendants are checked.
- `scope`: `tuple[str, ...] | None` — The names of the classes enclosing *parent*; none inside a function, where a class cannot be looked up.
- `imported`: `ImportedModule` — The module of *path*.

**Returns:** `Iterator[CodeRuleViolation]` — A violation for every undocumented class, function and field below *parent*. A method is skipped when its class cannot be looked up, and when it implements an abstract method, whose docstring suffices.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Recursive implementation.
- Key calls: `ast.iter_child_nodes`, `isinstance`, `self.undocumented_fields`, `ast.get_docstring`, `self.violation`, `self.first_line`, `self.undocumented_definitions`, `self.is_exempt_method`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/docstring_presence.py:53 (MissingDocstringChecker.violations)`

#### `MissingDocstringChecker.is_exempt_method`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/docstring_presence.py:L108-L123`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/docstring_presence.py#L108-L123) (16 LOC)

```python
@staticmethod
def is_exempt_method(*, parent: ast.AST, scope: tuple[str, ...] | None, node: ast.FunctionDef | ast.AsyncFunctionDef, imported: ImportedModule) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `parent`: `ast.AST`
- `scope`: `tuple[str, ...] | None`
- `node`: `ast.FunctionDef | ast.AsyncFunctionDef`
- `imported`: `ImportedModule`

**Returns:** `bool` — Whether *node* is a method that needs no docstring of its own: its class cannot be looked up, or it implements an abstract method.

**Implementation Details:**
- Key calls: `imported.implements_abstract_method`, `imported.class_named`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/docstring_presence.py:94 (MissingDocstringChecker.undocumented_definitions)`

#### `MissingDocstringChecker.first_line`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/docstring_presence.py:L126-L134`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/docstring_presence.py#L126-L134) (9 LOC)

```python
@staticmethod
def first_line(*, definition: ast.ClassDef | ast.FunctionDef | ast.AsyncFunctionDef) -> int
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `definition`: `ast.ClassDef | ast.FunctionDef | ast.AsyncFunctionDef`

**Returns:** `int` — The line of the first decorator of *definition*, else of its keyword.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/docstring_presence.py:100 (MissingDocstringChecker.undocumented_definitions)`, `krrood/krrood-development-tools/src/krrood/development_tools/agents/docstring_presence.py:81 (MissingDocstringChecker.undocumented_definitions)`

#### `MissingDocstringChecker.undocumented_fields`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/docstring_presence.py:L136-L154`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/docstring_presence.py#L136-L154) (19 LOC)

```python
def undocumented_fields(self, *, path: Path, definition: ast.ClassDef) -> Iterator[CodeRuleViolation]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `path`: `Path`
- `definition`: `ast.ClassDef`

**Returns:** `Iterator[CodeRuleViolation]` — A violation for every annotated assignment in *definition*'s body that no string literal directly follows.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `enumerate`, `isinstance`, `SourceProse.is_string`, `self.violation`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/docstring_presence.py:76 (MissingDocstringChecker.undocumented_definitions)`

#### `MissingDocstringChecker.violation`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/docstring_presence.py:L157-L169`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/docstring_presence.py#L157-L169) (13 LOC)

```python
@staticmethod
def violation(*, path: Path, kind: DocumentedKind, first_line: int, last_line: int) -> CodeRuleViolation
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `path`: `Path`
- `kind`: `DocumentedKind`
- `first_line`: `int`
- `last_line`: `int`

**Returns:** `CodeRuleViolation` — The violation of the undocumented *kind* of code spanning *first_line* to *last_line* of *path*.

**Implementation Details:**
- Key calls: `CodeRuleViolation`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/docstring_presence.py:47 (MissingDocstringChecker.violations)`, `krrood/krrood-development-tools/src/krrood/development_tools/agents/docstring_presence.py:97 (MissingDocstringChecker.undocumented_definitions)`, `krrood/krrood-development-tools/src/krrood/development_tools/agents/docstring_presence.py:78 (MissingDocstringChecker.undocumented_definitions)`, `krrood/krrood-development-tools/src/krrood/development_tools/agents/docstring_presence.py:149 (MissingDocstringChecker.undocumented_fields)`
