[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-development-tools`)](../../../../README.md)

# Module `krrood.development_tools.agents.positional_parameters`

- **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/positional_parameters.py`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/positional_parameters.py) (323 lines)
- **Package / Subpackage:** `krrood/krrood-development-tools`
- **Definitions:** 9 classes, 0 top-level functions, 9 total functions/methods (9 active, 0 test-only, 0 unreferenced)

## Overview

Provides AST/runtime helpers (`SourceClasses`, `ClassDefinition`, `NameDispatchingBase`) and two `CodeRuleChecker` classes: `PositionalFieldsChecker` (requiring `@dataclass(kw_only=True)` except for `Enum` mixins) and `PositionalParametersChecker` (requiring `*` before method parameters after `self`/`cls`, exempting dunders, property accessors, `@called_positionally`, installed base overrides, and `ast.NodeVisitor.visit_*` dispatch methods).

> **Module docstring:** Finds dataclasses whose fields, and methods whose parameters, can be passed
positionally.

## Contents

- **Classes:** [`DataclassSyntax`](#class-dataclasssyntax) (0 methods), [`ImplicitArgumentDecorator`](#class-implicitargumentdecorator) (0 methods), [`NameDispatch`](#class-namedispatch) (0 methods), [`NameDispatchingBase`](#class-namedispatchingbase) (0 methods), [`PositionallyCalledAccessor`](#class-positionallycalledaccessor) (0 methods), [`ClassDefinition`](#class-classdefinition) (0 methods), [`SourceClasses`](#class-sourceclasses) (2 methods), [`PositionalFieldsChecker`](#class-positionalfieldschecker) (4 methods), [`PositionalParametersChecker`](#class-positionalparameterschecker) (3 methods)

## Classes

### Class `DataclassSyntax`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/positional_parameters.py:L26-L39`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/positional_parameters.py#L26-L39) | **Bases:** `StrEnum` | **Class references:** 4 prod, 0 test

The names a dataclass declaration is written with.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ImplicitArgumentDecorator`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/positional_parameters.py:L42-L50`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/positional_parameters.py#L42-L50) | **Bases:** `StrEnum` | **Class references:** 1 prod, 0 test

The decorators deciding whether a method receives an implicit first argument.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `NameDispatch`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/positional_parameters.py:L54-L68`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/positional_parameters.py#L54-L68) | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 1 prod, 0 test

An installed base class that calls the methods of its subclasses whose names start
with a prefix, passing their arguments positionally.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `base` | `type` | *(required)* | The base class. |
| `method_prefix` | `str` | *(required)* | The start of the names of the methods it calls. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `NameDispatchingBase`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/positional_parameters.py:L71-L79`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/positional_parameters.py#L71-L79) | **Bases:** `NameDispatch`, `Enum` | **Class references:** 1 prod, 0 test

The installed base classes dispatching to methods by name.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PositionallyCalledAccessor`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/positional_parameters.py:L82-L88`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/positional_parameters.py#L82-L88) | **Bases:** `StrEnum` | **Class references:** 1 prod, 0 test

The property accessors Python calls with a positional argument.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ClassDefinition`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/positional_parameters.py:L95-L109`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/positional_parameters.py#L95-L109) | **Decorators:** `@dataclass(frozen=True, kw_only=True)` | **Class references:** 4 prod, 0 test

A class definition in a source file.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `node` | `ast.ClassDef` | *(required)* | The definition's syntax tree. |
| `scope` | `tuple[str, ...] \| None` | *(required)* | The names of the class and the classes enclosing it; none for a class inside a function, which cannot be looked up. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SourceClasses`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/positional_parameters.py:L113-L150`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/positional_parameters.py#L113-L150) | **Decorators:** `@dataclass(frozen=True, kw_only=True)` | **Class references:** 2 prod, 0 test

The class definitions of one source file.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `path` | `Path` | *(required)* | The source file. |

#### `SourceClasses.definitions`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/positional_parameters.py:L123-L129`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/positional_parameters.py#L123-L129) (7 LOC)

```python
def definitions(self) -> Iterator[ClassDefinition]
```

**Explanation:** Implementation defined in source.

**Returns:** `Iterator[ClassDefinition]` — Every class definition in the file, at any depth.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `self.definitions_below`, `ast.parse`, `self.path.read_text`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/positional_parameters.py:167 (PositionalFieldsChecker.violations)`, `krrood/krrood-development-tools/src/krrood/development_tools/agents/positional_parameters.py:246 (PositionalParametersChecker.violations)`

#### `SourceClasses.definitions_below`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/positional_parameters.py:L131-L150`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/positional_parameters.py#L131-L150) (20 LOC)

```python
def definitions_below(self, *, parent: ast.AST, scope: tuple[str, ...] | None) -> Iterator[ClassDefinition]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `parent`: `ast.AST`
- `scope`: `tuple[str, ...] | None` — The names of the classes enclosing *parent*; none inside a function.

**Returns:** `Iterator[ClassDefinition]` — The class definitions below *parent*.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Recursive implementation.
- Key calls: `ast.iter_child_nodes`, `isinstance`, `ClassDefinition`, `self.definitions_below`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/positional_parameters.py:127 (SourceClasses.definitions)`

### Class `PositionalFieldsChecker`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/positional_parameters.py:L157-L221`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/positional_parameters.py#L157-L221) | **Bases:** `CodeRuleChecker` | **Decorators:** `@dataclass(frozen=True, kw_only=True)` | **Class references:** 2 prod, 3 test

Finds the dataclasses not declared with `kw_only=True`; a dataclass an
`enum.Enum` mixes in is exempt, as the enum passes member values
positionally.

#### `PositionalFieldsChecker.violations`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/positional_parameters.py:L165-L180`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/positional_parameters.py#L165-L180) (16 LOC)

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
- Key calls: `SourceClasses(path=path).definitions`, `SourceClasses`, `self.dataclass_decorator`, `self.is_keyword_only`, `self.is_enum_mixin`, `imported.class_named`, `CodeRuleViolation`, `ImportedModule`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.development_tools.agents.checker.CodeRuleChecker.violations) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.development_tools.agents.checker.CodeRuleChecker.violations`

#### `PositionalFieldsChecker.dataclass_decorator`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/positional_parameters.py:L183-L197`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/positional_parameters.py#L183-L197) (15 LOC)

```python
@staticmethod
def dataclass_decorator(*, node: ast.ClassDef) -> ast.expr | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `ast.ClassDef`

**Returns:** `ast.expr | None` — The decorator making *node* a dataclass; none when it is not one.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/positional_parameters.py:168 (PositionalFieldsChecker.violations)`

#### `PositionalFieldsChecker.is_keyword_only`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/positional_parameters.py:L200-L211`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/positional_parameters.py#L200-L211) (12 LOC)

```python
@staticmethod
def is_keyword_only(*, decorator: ast.expr) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `decorator`: `ast.expr`

**Returns:** `bool` — Whether *decorator* is called with `kw_only=True`.

**Implementation Details:**
- Key calls: `any`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/positional_parameters.py:169 (PositionalFieldsChecker.violations)`

#### `PositionalFieldsChecker.is_enum_mixin`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/positional_parameters.py:L214-L221`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/positional_parameters.py#L214-L221) (8 LOC)

```python
@staticmethod
def is_enum_mixin(*, cls: type | None) -> bool
```

**Explanation:** Implementation defined in source.

**Returns:** `bool` — Whether an `enum.Enum` subclasses *cls*; false when *cls* could not be imported.

**Implementation Details:**
- Key calls: `any`, `issubclass`, `recursive_subclasses`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/positional_parameters.py:171 (PositionalFieldsChecker.violations)`

### Class `PositionalParametersChecker`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/positional_parameters.py:L228-L323`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/positional_parameters.py#L228-L323) | **Bases:** `CodeRuleChecker` | **Decorators:** `@dataclass(frozen=True, kw_only=True)` | **Class references:** 2 prod, 3 test

Finds the methods taking a parameter besides `self` or `cls` that can be passed
positionally.

Dunder methods, property setters and deleters, overrides of a method an installed
base class defines, and methods marked with `called_positionally` are exempt,
since their callers pass positionally.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `installed_code` | `InstalledCode` | `field(default_factory=InstalledCode)` | The code whose base classes call the methods overriding theirs. |

#### `PositionalParametersChecker.violations`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/positional_parameters.py:L244-L264`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/positional_parameters.py#L244-L264) (21 LOC)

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
- Key calls: `SourceClasses(path=path).definitions`, `SourceClasses`, `isinstance`, `self.takes_positional_parameters`, `self.may_be_called_positionally`, `imported.class_named`, `CodeRuleViolation`, `ImportedModule`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.development_tools.agents.checker.CodeRuleChecker.violations) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.development_tools.agents.checker.CodeRuleChecker.violations`

#### `PositionalParametersChecker.takes_positional_parameters`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/positional_parameters.py:L267-L284`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/positional_parameters.py#L267-L284) (18 LOC)

```python
@staticmethod
def takes_positional_parameters(*, method: ast.FunctionDef | ast.AsyncFunctionDef) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `method`: `ast.FunctionDef | ast.AsyncFunctionDef`

**Returns:** `bool` — Whether a caller can pass a named parameter of *method* positionally, besides the instance or class the method receives.

**Implementation Details:**
- Key calls: `len`, `any`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/positional_parameters.py:250 (PositionalParametersChecker.violations)`

#### `PositionalParametersChecker.may_be_called_positionally`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/positional_parameters.py:L286-L323`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/positional_parameters.py#L286-L323) (38 LOC)

```python
def may_be_called_positionally(self, *, definition: ClassDefinition, method: ast.FunctionDef | ast.AsyncFunctionDef, cls: type | None) -> bool
```

**Explanation:** Determines whether a method is exempt from the keyword-only parameter rule. Returns `True` for dunder methods (`__*__`), property `.setter`/`.deleter` accessors, methods decorated with `@called_positionally`, classes with bases that failed runtime import (`cls is None`), methods inherited from stdlib/third-party `InstalledCode`, or methods matching a `NameDispatchingBase` prefix such as `ast.NodeVisitor.visit_*`.

**Parameters:**
- `definition`: `ClassDefinition` — The class defining *method*.
- `method`: `ast.FunctionDef | ast.AsyncFunctionDef`

**Returns:** `bool` — Whether Python or an installed base class may call *method* with positional arguments. For a class with bases that cannot be imported, this cannot be ruled out.

**Implementation Details:**
- Key calls: `self.installed_code.defines_inherited_method`, `any`, `issubclass`, `method.name.startswith`, `isinstance`, `list`, `method.name.endswith`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/positional_parameters.py:252 (PositionalParametersChecker.violations)`
