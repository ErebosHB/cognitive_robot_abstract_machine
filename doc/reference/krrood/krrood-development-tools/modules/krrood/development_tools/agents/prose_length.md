[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-development-tools`)](../../../../README.md)

# Module `krrood.development_tools.agents.prose_length`

- **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/prose_length.py`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/prose_length.py) (231 lines)
- **Package / Subpackage:** `krrood/krrood-development-tools`
- **Definitions:** 5 classes, 0 top-level functions, 7 total functions/methods (7 active, 0 test-only, 0 unreferenced)

## Overview

Implements `SourceProse` (extracting docstrings via AST and consecutive standalone comment blocks via `tokenize`, excluding section headers `# %%`, tool directives, indented literal blocks, and RST field lists) and `ProseLengthChecker` (enforcing maximum prose line limits of 4 lines for docstrings and 3 lines for comments).

> **Module docstring:** Finds docstrings and comment blocks whose prose runs longer than a line limit.

## Contents

- **Classes:** [`ProseKind`](#class-prosekind) (0 methods), [`ProsePattern`](#class-prosepattern) (1 methods), [`ProseBlock`](#class-proseblock) (0 methods), [`SourceProse`](#class-sourceprose) (5 methods), [`ProseLengthChecker`](#class-proselengthchecker) (1 methods)

## Classes

### Class `ProseKind`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/prose_length.py:L23-L36`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/prose_length.py#L23-L36) | **Bases:** `StrEnum` | **Class references:** 5 prod, 0 test

The kinds of prose measured.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ProsePattern`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/prose_length.py:L39-L65`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/prose_length.py#L39-L65) | **Bases:** `StrEnum` | **Class references:** 3 prod, 0 test

The patterns separating prose from the text around it, each matched at the start of
a line.

#### `ProsePattern.starts`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/prose_length.py:L61-L65`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/prose_length.py#L61-L65) (5 LOC)

```python
def starts(self, *, line: str) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `line`: `str`

**Returns:** `bool` — Whether *line* starts with this pattern.

**Implementation Details:**
- Key calls: `re.match`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-development-tools/src/krrood/development_tools/agents/prose_length.py:154 (SourceProse.docstring_block)`, `krrood/krrood-development-tools/src/krrood/development_tools/agents/prose_length.py:176 (SourceProse.comment_blocks)`, `krrood/krrood-development-tools/src/krrood/development_tools/agents/prose_length.py:174 (SourceProse.comment_blocks)`

### Class `ProseBlock`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/prose_length.py:L69-L93`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/prose_length.py#L69-L93) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 7 prod, 0 test

One docstring or run of comment lines in a source file.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `kind` | `ProseKind` | *(required)* | Whether the block is a docstring or a comment block. |
| `first_line` | `int` | *(required)* | The block's first line in the file, counting from one. |
| `last_line` | `int` | *(required)* | The block's last line in the file, counting from one. |
| `prose_lines` | `int` | *(required)* | How many of its lines are prose: for a docstring, the non-blank lines before its field list that are not indented below its own margin, such as a literal block. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SourceProse`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/prose_length.py:L97-L193`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/prose_length.py#L97-L193) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 3 prod, 2 test

The docstrings and comment blocks of one Python source.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `source` | `str` | *(required)* | The text of the Python source. |

#### `SourceProse.blocks`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/prose_length.py:L108-L112`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/prose_length.py#L108-L112) (5 LOC)

```python
@property
def blocks(self) -> list[ProseBlock]
```

**Explanation:** Every docstring and comment block, in no particular order.

**Returns:** `list[ProseBlock]` — Returns `[*self.docstrings(), *self.comment_blocks()]`.

**Implementation Details:**
- Key calls: `self.docstrings`, `self.comment_blocks`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 34)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/prose_length.py:217 (ProseLengthChecker.violations)`
- Test references: `test/krrood_test/dataset/stacking_blocks.py:216 (PutOnTray.effects)`, `test/krrood_test/test_development_tools/test_prose_length.py:43 (test_field_lists_and_literal_blocks_are_not_prose)`, `test/krrood_test/test_planning/test_assertive_knowledge_action.py:284 (test_insertion_effect_appends_to_the_collection)`, `test/krrood_test/test_planning/test_effect.py:84 (test_effect_changes_each_selected_binding_once)`, `test/krrood_test/test_planning/test_effect.py:89 (test_effect_changes_each_selected_binding_once)` (+29 more)

#### `SourceProse.docstrings`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/prose_length.py:L114-L133`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/prose_length.py#L114-L133) (20 LOC)

```python
def docstrings(self) -> Iterator[ProseBlock]
```

**Explanation:** Implementation defined in source.

**Returns:** `Iterator[ProseBlock]` — The docstring of the module and of every class and function, and every attribute docstring directly below an assignment in a module or class body.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `ast.walk`, `ast.parse`, `isinstance`, `enumerate`, `self.is_string`, `self.docstring_block`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/prose_length.py:112 (SourceProse.blocks)`

#### `SourceProse.is_string`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/prose_length.py:L136-L144`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/prose_length.py#L136-L144) (9 LOC)

```python
@staticmethod
def is_string(*, statement: ast.stmt) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `statement`: `ast.stmt`

**Returns:** `bool` — Whether *statement* is a bare string literal.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/docstring_presence.py:147 (MissingDocstringChecker.undocumented_fields)`, `krrood/krrood-development-tools/src/krrood/development_tools/agents/prose_length.py:125 (SourceProse.docstrings)`

#### `SourceProse.docstring_block`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/prose_length.py:L147-L163`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/prose_length.py#L147-L163) (17 LOC)

```python
@staticmethod
def docstring_block(*, statement: ast.Expr) -> ProseBlock
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `statement`: `ast.Expr` — A bare string literal.

**Returns:** `ProseBlock` — It, measured as a docstring.

**Implementation Details:**
- Key calls: `ProseBlock`, `inspect.cleandoc(statement.value.value).splitlines`, `inspect.cleandoc`, `ProsePattern.FIELD_LIST_ITEM.starts`, `line.strip`, `line[0].isspace`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/prose_length.py:133 (SourceProse.docstrings)`

#### `SourceProse.comment_blocks`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/prose_length.py:L165-L193`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/prose_length.py#L165-L193) (29 LOC)

```python
def comment_blocks(self) -> Iterator[ProseBlock]
```

**Explanation:** Tokenizes `self.source` with `tokenize.generate_tokens` to yield `ProseBlock` objects for every contiguous run of full-line comments (`token.line.strip() == token.string`). Filters out `# %%` section headers and tool directives (`noqa`, `type:`, `pragma`, `fmt:`, `ruff:`, shebangs, encoding headers), flushing a block whenever a line gap interrupts consecutive comment line numbers.

**Returns:** `Iterator[ProseBlock]` — Every run of consecutive lines holding only a comment, section headers and comments addressed to tools left out.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `ProseBlock`, `len`, `tokenize.generate_tokens`, `io.StringIO`, `token.line.strip`, `ProsePattern.SECTION_HEADER.starts`, `ProsePattern.TOOL_DIRECTIVE.starts`, `lines.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/prose_length.py:112 (SourceProse.blocks)`

### Class `ProseLengthChecker`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/prose_length.py:L200-L231`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/prose_length.py#L200-L231) | **Bases:** `CodeRuleChecker` | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 4 prod, 10 test

Finds the docstrings and comment blocks holding more prose lines than their limit.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `docstring_lines` | `int` | `4` | The most prose lines a docstring may hold. |
| `comment_lines` | `int` | `3` | The most lines a comment block may hold. |

#### `ProseLengthChecker.violations`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/prose_length.py:L216-L231`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/prose_length.py#L216-L231) (16 LOC)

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
- Key calls: `SourceProse`, `path.read_text`, `CodeRuleViolation`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.development_tools.agents.checker.CodeRuleChecker.violations) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.development_tools.agents.checker.CodeRuleChecker.violations`
- Test references: `test/krrood_test/test_development_tools/test_prose_length.py:29 (overlong_first_lines)`, `test/krrood_test/test_development_tools/test_prose_length.py:72 (test_a_raised_limit_lets_the_block_through)`
