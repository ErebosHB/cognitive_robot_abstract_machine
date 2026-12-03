[Master Index](../../../../README.md) / [Package Guide (`krrood/krrood-core`)](../../README.md)

# Module `krrood.exceptions`

- **Source:** [`krrood/krrood-core/src/krrood/exceptions.py`](../../../../../../krrood/krrood-core/src/krrood/exceptions.py) (395 lines)
- **Package / Subpackage:** `krrood/krrood-core`
- **Definitions:** 15 classes, 0 top-level functions, 28 total functions/methods (28 active, 0 test-only, 0 unreferenced)

## Overview

Establishes CRAM's repository-wide structured exception hierarchy rooted at `DataclassException` (combining `Exception`, the `CanBehaveLikeDataclassException` protocol, `DataclassFieldDescriptorOwner`, and `ABC`). It exposes Python's `__cause__` and `__context__` exception-chaining slots as dataclass fields (`raised_from` via `CauseLink` and `raised_while_handling` via `ContextLink`) so exceptions round-trip cleanly through serialization and ORM layers, alongside core `krrood` error subclasses such as `InputError`, `MismatchingNumberOfGenericParametersAndResolvedTypes`, `UnboundGenericParameter`, `NoDefaultValueFound`, `SubprocessExecutionError`, and source/path parsing errors.

## Contents

- **Classes:** [`CanBehaveLikeDataclassException`](#class-canbehavelikedataclassexception) (2 methods), [`CauseLink`](#class-causelink) (2 methods), [`ContextLink`](#class-contextlink) (2 methods), [`DataclassException`](#class-dataclassexception) (2 methods), [`InputError`](#class-inputerror) (0 methods), [`MismatchingNumberOfGenericParametersAndResolvedTypes`](#class-mismatchingnumberofgenericparametersandresolvedtypes) (2 methods), [`UnboundGenericParameter`](#class-unboundgenericparameter) (2 methods), [`ModuleNotFoundForConvertingImportsToAbsolute`](#class-modulenotfoundforconvertingimportstoabsolute) (2 methods), [`NoSourceDataToParseImportsFrom`](#class-nosourcedatatoparseimportsfrom) (2 methods), [`NoModuleSourceProvided`](#class-nomodulesourceprovided) (2 methods), [`NoDefaultValueFound`](#class-nodefaultvaluefound) (2 methods), [`PackageNameNotFoundError`](#class-packagenamenotfounderror) (2 methods), [`PathMissingRequiredPartsError`](#class-pathmissingrequiredpartserror) (2 methods), [`SubprocessExecutionError`](#class-subprocessexecutionerror) (2 methods), [`SourceDataNotProvided`](#class-sourcedatanotprovided) (2 methods)

## Classes

### Class `CanBehaveLikeDataclassException`

**Source:** [`krrood/krrood-core/src/krrood/exceptions.py:L16-L31`](../../../../../../krrood/krrood-core/src/krrood/exceptions.py#L16-L31) | **Bases:** `Protocol` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

A structural template that indicates the matching class is an exception or can be treated as one.

#### `CanBehaveLikeDataclassException.error_message`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/exceptions.py:L22-L25`](../../../../../../krrood/krrood-core/src/krrood/exceptions.py#L22-L25) (4 LOC)

```python
@abstractmethod
def error_message(self) -> str
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 2)
- Overridden by: `cognitive_robot_abstract_machine.exceptions.MissingORMGeneratorError.error_message`, `cognitive_robot_abstract_machine.exceptions.OrmGenerationFailedError.error_message`, `cognitive_robot_abstract_machine.exceptions.MissingORMBuildChoiceError.error_message`, `cognitive_robot_abstract_machine.exceptions.UnknownORMBuildChoiceError.error_message`, `cognitive_robot_abstract_machine.exceptions.UnknownOrmPackageError.error_message`, `cognitive_robot_abstract_machine.exceptions.UnorderableOrmInterfacesError.error_message`, `coraplex.exceptions.PlanNotCompiled.error_message`, `coraplex.exceptions.DebuggingWithoutRosNode.error_message` (+679 more)
- Intra-package callers: `krrood/krrood-core/src/krrood/exceptions.py:106 (DataclassException.__post_init__)`, `krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/design_principles.py:156 (ExceptionModellingRules)`, `krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/design_principles.py:190 (ExceptionModellingRules)`
- Test references: `test/krrood_test/test_development_tools/test_agents_instructions.py:233 (test_a_method_is_named_by_its_own_name)`, `test/krrood_test/test_development_tools/test_agents_instructions.py:232 (test_a_method_is_named_by_its_own_name)`

#### `CanBehaveLikeDataclassException.suggest_correction`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/exceptions.py:L28-L31`](../../../../../../krrood/krrood-core/src/krrood/exceptions.py#L28-L31) (4 LOC)

```python
@abstractmethod
def suggest_correction(self) -> str
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overridden by: `cognitive_robot_abstract_machine.exceptions.MissingORMGeneratorError.suggest_correction`, `cognitive_robot_abstract_machine.exceptions.OrmGenerationFailedError.suggest_correction`, `cognitive_robot_abstract_machine.exceptions.MissingORMBuildChoiceError.suggest_correction`, `cognitive_robot_abstract_machine.exceptions.UnknownORMBuildChoiceError.suggest_correction`, `cognitive_robot_abstract_machine.exceptions.UnknownOrmPackageError.suggest_correction`, `cognitive_robot_abstract_machine.exceptions.UnorderableOrmInterfacesError.suggest_correction`, `coraplex.exceptions.PlanNotCompiled.suggest_correction`, `coraplex.exceptions.DebuggingWithoutRosNode.suggest_correction` (+673 more)
- Intra-package callers: `krrood/krrood-core/src/krrood/exceptions.py:107 (DataclassException.__post_init__)`, `krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/design_principles.py:191 (ExceptionModellingRules)`

### Class `CauseLink`

**Source:** [`krrood/krrood-core/src/krrood/exceptions.py:L38-L52`](../../../../../../krrood/krrood-core/src/krrood/exceptions.py#L38-L52) | **Bases:** `DataclassFieldDescriptor` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 1 prod, 0 test

The link to the exception that an exception was raised from with `raise ... from`.

> **Note:** Writing the cause also suppresses the context in tracebacks, so writing the
    cause the exception already has does nothing.

#### `CauseLink.read`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-core/src/krrood/exceptions.py:L46-L47`](../../../../../../krrood/krrood-core/src/krrood/exceptions.py#L46-L47) (2 LOC)

```python
def read(self, *, instance: BaseException) -> BaseException | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `instance`: `BaseException` — The instance that owns the field.

**Returns:** `BaseException | None` — The value of the field.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.patterns.dataclass_field_descriptor.DataclassFieldDescriptor.read) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.patterns.dataclass_field_descriptor.DataclassFieldDescriptor.read`

#### `CauseLink.write`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-core/src/krrood/exceptions.py:L49-L52`](../../../../../../krrood/krrood-core/src/krrood/exceptions.py#L49-L52) (4 LOC)

```python
def write(self, *, instance: BaseException, value: BaseException | None) -> None
```

**Explanation (Inherited from `krrood.patterns.dataclass_field_descriptor.DataclassFieldDescriptor.write`):** Keep the value of the field.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `instance`: `BaseException` — The instance that owns the field.
- `value`: `BaseException | None` — The new value of the field.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.patterns.dataclass_field_descriptor.DataclassFieldDescriptor.write) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.patterns.dataclass_field_descriptor.DataclassFieldDescriptor.write`

### Class `ContextLink`

**Source:** [`krrood/krrood-core/src/krrood/exceptions.py:L56-L66`](../../../../../../krrood/krrood-core/src/krrood/exceptions.py#L56-L66) | **Bases:** `DataclassFieldDescriptor` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 1 prod, 0 test

The link to the exception that was being handled when an exception was raised,
recorded whether or not `raise ... from` was used.

#### `ContextLink.read`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-core/src/krrood/exceptions.py:L62-L63`](../../../../../../krrood/krrood-core/src/krrood/exceptions.py#L62-L63) (2 LOC)

```python
def read(self, *, instance: BaseException) -> BaseException | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `instance`: `BaseException` — The instance that owns the field.

**Returns:** `BaseException | None` — The value of the field.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.patterns.dataclass_field_descriptor.DataclassFieldDescriptor.read) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.patterns.dataclass_field_descriptor.DataclassFieldDescriptor.read`

#### `ContextLink.write`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-core/src/krrood/exceptions.py:L65-L66`](../../../../../../krrood/krrood-core/src/krrood/exceptions.py#L65-L66) (2 LOC)

```python
def write(self, *, instance: BaseException, value: BaseException | None) -> None
```

**Explanation (Inherited from `krrood.patterns.dataclass_field_descriptor.DataclassFieldDescriptor.write`):** Keep the value of the field.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `instance`: `BaseException` — The instance that owns the field.
- `value`: `BaseException | None` — The new value of the field.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.patterns.dataclass_field_descriptor.DataclassFieldDescriptor.write) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.patterns.dataclass_field_descriptor.DataclassFieldDescriptor.write`

### Class `DataclassException`

**Source:** [`krrood/krrood-core/src/krrood/exceptions.py:L73-L115`](../../../../../../krrood/krrood-core/src/krrood/exceptions.py#L73-L115) | **Bases:** `Exception`, `CanBehaveLikeDataclassException`, `DataclassFieldDescriptorOwner`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 50 prod, 30 test

A base exception class for dataclass-based exceptions.
Subclasses implement error_message() and suggest_correction(); both are evaluated at
construction time and composed into the actual exception message (the args passed to
Exception). A non-empty suggest_correction() is rendered as a trailing "Suggestion: ..." line.
Subclasses that override __post_init__ must call super().__post_init__() at the end.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `print_stack_trace` | `bool` | `field(default=True, kw_only=True)` | Whether the stack trace of this exception should be printed when it is handled. |
| `raised_from` | `Exception \| None` | `field(default=None, kw_only=True)` | The exception this one was raised from with `raise ... from`, if any. |
| `raised_while_handling` | `Exception \| None` | `field(default=None, kw_only=True)` | The exception that was being handled when this one was raised, if any. |

#### `DataclassException.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-core/src/krrood/exceptions.py:L99-L110`](../../../../../../krrood/krrood-core/src/krrood/exceptions.py#L99-L110) (12 LOC)

```python
def __post_init__(self)
```

**Explanation:** Enforces abstract-method implementation checks manually (because `BaseException.__new__` bypasses Python's normal `ABC` instantiation guard, raising `TypeError` listing any remaining `__abstractmethods__`). It then evaluates `self.error_message()` and `self.suggest_correction()`, appends a `"Suggestion: ..."` line when a correction is provided, and passes the formatted message to `super().__init__(message)` so the exception's `.args` contain the rendered text.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().__init__`, `super`, `self.suggest_correction`, `self.error_message`, `getattr`, `type`, `TypeError`, `', '.join`, `sorted`
- Raises: `TypeError`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overridden by: `robokudo.io.exceptions.CameraDistortionModelMissing.__post_init__`, `robokudo.io.exceptions.UnsupportedCameraDistortionModel.__post_init__`, `robokudo.io.exceptions.CameraFrameIsReferenceFrame.__post_init__`, `robokudo.io.exceptions.FrameNamesSeveralBodies.__post_init__`

#### `DataclassException.__str__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-core/src/krrood/exceptions.py:L112-L115`](../../../../../../krrood/krrood-core/src/krrood/exceptions.py#L112-L115) (4 LOC)

```python
def __str__(self) -> str
```

**Explanation:** Delegates directly to `Exception.__str__(self)` instead of allowing standard-library exception mixins like `KeyError` to override `__str__` with `repr(self.args)`. This guarantees that every `DataclassException` subclass consistently renders the plain human-readable message baked into `.args` during `__post_init__`.

**Returns:** `str`

**Implementation Details:**
- Key calls: `Exception.__str__`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `InputError`

**Source:** [`krrood/krrood-core/src/krrood/exceptions.py:L123-L126`](../../../../../../krrood/krrood-core/src/krrood/exceptions.py#L123-L126) | **Bases:** `DataclassException`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 22 prod, 1 test

Raised when there is an error with user input.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MismatchingNumberOfGenericParametersAndResolvedTypes`

**Source:** [`krrood/krrood-core/src/krrood/exceptions.py:L130-L159`](../../../../../../krrood/krrood-core/src/krrood/exceptions.py#L130-L159) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

Raised when the number of generic parameters does not match the number of resolved types.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `affected_class` | `type` | *(required)* | The class that has the generic parameters. |
| `parameters` | `list[type]` | *(required)* | The generic parameters of the class. |
| `resolved_types` | `tuple[type, ...]` | *(required)* | The resolved types for the generic parameters. |

#### `MismatchingNumberOfGenericParametersAndResolvedTypes.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-core/src/krrood/exceptions.py:L150-L156`](../../../../../../krrood/krrood-core/src/krrood/exceptions.py#L150-L156) (7 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `MismatchingNumberOfGenericParametersAndResolvedTypes.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-core/src/krrood/exceptions.py:L158-L159`](../../../../../../krrood/krrood-core/src/krrood/exceptions.py#L158-L159) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UnboundGenericParameter`

**Source:** [`krrood/krrood-core/src/krrood/exceptions.py:L163-L186`](../../../../../../krrood/krrood-core/src/krrood/exceptions.py#L163-L186) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 5 test

Raised when a generic type parameter is read back from a class that binds it to no
concrete type.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `affected_class` | `type` | *(required)* | The class the parameter was read from. |
| `parameter` | `Any` | *(required)* | The type parameter that is left unbound. |

#### `UnboundGenericParameter.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-core/src/krrood/exceptions.py:L179-L180`](../../../../../../krrood/krrood-core/src/krrood/exceptions.py#L179-L180) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnboundGenericParameter.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-core/src/krrood/exceptions.py:L182-L186`](../../../../../../krrood/krrood-core/src/krrood/exceptions.py#L182-L186) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `ModuleNotFoundForConvertingImportsToAbsolute`

**Source:** [`krrood/krrood-core/src/krrood/exceptions.py:L190-L211`](../../../../../../krrood/krrood-core/src/krrood/exceptions.py#L190-L211) | **Bases:** `InputError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when the current module is not given and/or not found for relative import conversion.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `path` | `str \| None` | `field(kw_only=True, default=None)` | The path to the file that contains the relative import. |
| `source_code` | `str \| None` | `field(kw_only=True, default=None)` | The source code of the file that contains the relative import. |

#### `ModuleNotFoundForConvertingImportsToAbsolute.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-core/src/krrood/exceptions.py:L204-L208`](../../../../../../krrood/krrood-core/src/krrood/exceptions.py#L204-L208) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `ModuleNotFoundForConvertingImportsToAbsolute.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-core/src/krrood/exceptions.py:L210-L211`](../../../../../../krrood/krrood-core/src/krrood/exceptions.py#L210-L211) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NoSourceDataToParseImportsFrom`

**Source:** [`krrood/krrood-core/src/krrood/exceptions.py:L215-L241`](../../../../../../krrood/krrood-core/src/krrood/exceptions.py#L215-L241) | **Bases:** `InputError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when there is no source data given to parse imports from.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `module` | `types.ModuleType \| None` | `None` | The module to parse imports from. |
| `file_path` | `str \| None` | `None` | The file path to the module to parse imports from. |
| `ast_tree` | `ast.AST \| None` | `None` | The AST tree to parse imports from. |

#### `NoSourceDataToParseImportsFrom.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-core/src/krrood/exceptions.py:L233-L238`](../../../../../../krrood/krrood-core/src/krrood/exceptions.py#L233-L238) (6 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NoSourceDataToParseImportsFrom.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-core/src/krrood/exceptions.py:L240-L241`](../../../../../../krrood/krrood-core/src/krrood/exceptions.py#L240-L241) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NoModuleSourceProvided`

**Source:** [`krrood/krrood-core/src/krrood/exceptions.py:L245-L266`](../../../../../../krrood/krrood-core/src/krrood/exceptions.py#L245-L266) | **Bases:** `InputError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Raised when there is no source module data given to parse imports from.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `imported_module_path` | `str \| None` | `None` | The file path to the module to parse imports from. |
| `module_name` | `str \| None` | `None` | The module to parse imports from. |

#### `NoModuleSourceProvided.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-core/src/krrood/exceptions.py:L259-L263`](../../../../../../krrood/krrood-core/src/krrood/exceptions.py#L259-L263) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NoModuleSourceProvided.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-core/src/krrood/exceptions.py:L265-L266`](../../../../../../krrood/krrood-core/src/krrood/exceptions.py#L265-L266) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NoDefaultValueFound`

**Source:** [`krrood/krrood-core/src/krrood/exceptions.py:L270-L288`](../../../../../../krrood/krrood-core/src/krrood/exceptions.py#L270-L288) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Raised when no default value for a given field in a dataclass is found.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `clazz` | `type` | *(required)* | The class where the field is defined. |
| `field_name` | `str` | *(required)* | The name of the field for which no default value was found. |

#### `NoDefaultValueFound.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-core/src/krrood/exceptions.py:L284-L285`](../../../../../../krrood/krrood-core/src/krrood/exceptions.py#L284-L285) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NoDefaultValueFound.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-core/src/krrood/exceptions.py:L287-L288`](../../../../../../krrood/krrood-core/src/krrood/exceptions.py#L287-L288) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `PackageNameNotFoundError`

**Source:** [`krrood/krrood-core/src/krrood/exceptions.py:L292-L310`](../../../../../../krrood/krrood-core/src/krrood/exceptions.py#L292-L310) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Raised when a package name is not found in a given path.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `package_name` | `str` | *(required)* | The package name that was not found. |
| `path` | `str` | *(required)* | The path where the package name was not found. |

#### `PackageNameNotFoundError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-core/src/krrood/exceptions.py:L306-L307`](../../../../../../krrood/krrood-core/src/krrood/exceptions.py#L306-L307) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `PackageNameNotFoundError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-core/src/krrood/exceptions.py:L309-L310`](../../../../../../krrood/krrood-core/src/krrood/exceptions.py#L309-L310) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `PathMissingRequiredPartsError`

**Source:** [`krrood/krrood-core/src/krrood/exceptions.py:L314-L333`](../../../../../../krrood/krrood-core/src/krrood/exceptions.py#L314-L333) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Raised when a path does not contain all required parts.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `required_parts` | `list[str]` | *(required)* | The required parts that were missing from the path. |
| `path` | `str` | *(required)* | The path that was missing required parts. |

#### `PathMissingRequiredPartsError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-core/src/krrood/exceptions.py:L329-L330`](../../../../../../krrood/krrood-core/src/krrood/exceptions.py#L329-L330) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `', '.join`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `PathMissingRequiredPartsError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-core/src/krrood/exceptions.py:L332-L333`](../../../../../../krrood/krrood-core/src/krrood/exceptions.py#L332-L333) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `SubprocessExecutionError`

**Source:** [`krrood/krrood-core/src/krrood/exceptions.py:L337-L366`](../../../../../../krrood/krrood-core/src/krrood/exceptions.py#L337-L366) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

Raised when a subprocess execution fails.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `command` | `str` | *(required)* | The command that was executed. |
| `return_code` | `int` | *(required)* | The return code of the subprocess. |
| `stdout` | `str` | *(required)* | The standard output of the subprocess. |
| `stderr` | `str` | *(required)* | The standard error of the subprocess. |

#### `SubprocessExecutionError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-core/src/krrood/exceptions.py:L359-L363`](../../../../../../krrood/krrood-core/src/krrood/exceptions.py#L359-L363) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `SubprocessExecutionError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-core/src/krrood/exceptions.py:L365-L366`](../../../../../../krrood/krrood-core/src/krrood/exceptions.py#L365-L366) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `SourceDataNotProvided`

**Source:** [`krrood/krrood-core/src/krrood/exceptions.py:L370-L395`](../../../../../../krrood/krrood-core/src/krrood/exceptions.py#L370-L395) | **Bases:** `InputError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 4 test

Raised when no source data is provided.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `file_path` | `str \| None` | `None` | The file path that was missing source data. |
| `tree` | `ast.AST \| None` | `None` | The AST tree that was missing source data. |
| `source_code` | `str \| None` | `None` | The source code that was missing. |

#### `SourceDataNotProvided.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-core/src/krrood/exceptions.py:L388-L392`](../../../../../../krrood/krrood-core/src/krrood/exceptions.py#L388-L392) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `SourceDataNotProvided.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-core/src/krrood/exceptions.py:L394-L395`](../../../../../../krrood/krrood-core/src/krrood/exceptions.py#L394-L395) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
