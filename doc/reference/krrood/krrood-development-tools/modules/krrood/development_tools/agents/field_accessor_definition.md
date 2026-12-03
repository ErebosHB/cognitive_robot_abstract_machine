[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-development-tools`)](../../../../README.md)

# Module `krrood.development_tools.agents.field_accessor_definition`

- **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/field_accessor_definition.py`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/field_accessor_definition.py) (142 lines)
- **Package / Subpackage:** `krrood/krrood-development-tools`
- **Definitions:** 2 classes, 0 top-level functions, 5 total functions/methods (5 active, 0 test-only, 0 unreferenced)

## Overview

Implements `HandWrittenFieldAccessorChecker` and `HandWrittenAccessor` to enforce descriptor standardization: flags any class other than `DataclassFieldDescriptor` defining `__set__`, as well as any `@dataclass` property setter whose name matches an annotated field (with or without a leading underscore).

> **Module docstring:** Finds field accessors written by hand instead of on
`krrood.patterns.dataclass_field_descriptor.DataclassFieldDescriptor`.

## Contents

- **Classes:** [`HandWrittenAccessor`](#class-handwrittenaccessor) (0 methods), [`HandWrittenFieldAccessorChecker`](#class-handwrittenfieldaccessorchecker) (5 methods)

## Classes

### Class `HandWrittenAccessor`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/field_accessor_definition.py:L23-L43`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/field_accessor_definition.py#L23-L43) | **Bases:** `StrEnum` | **Class references:** 3 prod, 3 test

The ways of managing a field by hand, each valued with how to fix it.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HandWrittenFieldAccessorChecker`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/field_accessor_definition.py:L50-L142`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/field_accessor_definition.py#L50-L142) | **Bases:** `CodeRuleChecker` | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 2 prod, 3 test

Finds every class but `base_class` that defines `__set__`, and every
property setter that manages a field of a dataclass.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `base_class` | `type` | `DataclassFieldDescriptor` | The one class allowed to define `__set__`. |

#### `HandWrittenFieldAccessorChecker.violations`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/field_accessor_definition.py:L62-L79`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/field_accessor_definition.py#L62-L79) (18 LOC)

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
- Key calls: `ast.walk`, `ast.parse`, `path.read_text`, `isinstance`, `self.hand_written_accessor`, `CodeRuleViolation`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.development_tools.agents.checker.CodeRuleChecker.violations) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.development_tools.agents.checker.CodeRuleChecker.violations`
- Test references: `test/krrood_test/test_development_tools/test_field_accessor_definition.py:28 (test_a_hand_written_data_descriptor_and_a_dataclass_property_setter_are_reported)`, `test/krrood_test/test_development_tools/test_field_accessor_definition.py:52 (test_the_field_descriptor_base_may_define_its_own_setter)`

#### `HandWrittenFieldAccessorChecker.hand_written_accessor`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/field_accessor_definition.py:L81-L105`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/field_accessor_definition.py#L81-L105) (25 LOC)

```python
def hand_written_accessor(self, *, path: Path, definition: ast.ClassDef, statement: ast.stmt) -> HandWrittenAccessor | None
```

**Explanation:** Inspects a single `statement` inside a `ClassDef` body to detect forbidden manual field accessors. Returns `HandWrittenAccessor.DATA_DESCRIPTOR` if a function is named `__set__` on any class other than `self.base_class` (`DataclassFieldDescriptor`), or `HandWrittenAccessor.DATACLASS_PROPERTY_SETTER` if the enclosing class is decorated with `@dataclass` and a `*.setter`-decorated method shares a name with one of its annotated fields (ignoring leading `_`).

**Parameters:**
- `path`: `Path` — The file *definition* is in.
- `definition`: `ast.ClassDef` — A class definition.
- `statement`: `ast.stmt` — A statement of its body.

**Returns:** `HandWrittenAccessor | None` — How *statement* manages a field by hand; none if it does not.

**Implementation Details:**
- Key calls: `any`, `isinstance`, `self.field_names`, `self.is_dataclass`, `self.is_base_class`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/field_accessor_definition.py:67 (HandWrittenFieldAccessorChecker.violations)`

#### `HandWrittenFieldAccessorChecker.field_names`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/field_accessor_definition.py:L108-L119`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/field_accessor_definition.py#L108-L119) (12 LOC)

```python
@staticmethod
def field_names(*, definition: ast.ClassDef) -> set[str]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `definition`: `ast.ClassDef`

**Returns:** `set[str]` — The names a field of *definition* is reached by: each field's own name and, for a field with a leading underscore, the name without it.

**Implementation Details:**
- Key calls: `name.removeprefix`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/field_accessor_definition.py:101 (HandWrittenFieldAccessorChecker.hand_written_accessor)`

#### `HandWrittenFieldAccessorChecker.is_base_class`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/field_accessor_definition.py:L121-L127`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/field_accessor_definition.py#L121-L127) (7 LOC)

```python
def is_base_class(self, *, path: Path, definition: ast.ClassDef) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `path`: `Path`
- `definition`: `ast.ClassDef`

**Returns:** `bool` — Whether *definition* in *path* is the definition of `base_class`.

**Implementation Details:**
- Key calls: `path.resolve`, `Path(inspect.getsourcefile(self.base_class)).resolve`, `Path`, `inspect.getsourcefile`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/field_accessor_definition.py:92 (HandWrittenFieldAccessorChecker.hand_written_accessor)`

#### `HandWrittenFieldAccessorChecker.is_dataclass`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/field_accessor_definition.py:L130-L142`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/field_accessor_definition.py#L130-L142) (13 LOC)

```python
@staticmethod
def is_dataclass(*, definition: ast.ClassDef) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `definition`: `ast.ClassDef`

**Returns:** `bool` — Whether *definition* is decorated with `dataclasses.dataclass`, called or not.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 6, tests: 1)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/field_accessor_definition.py:96 (HandWrittenFieldAccessorChecker.hand_written_accessor)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_example_domain.py:84 (test_all_example_classes_present_and_dataclasses)`
