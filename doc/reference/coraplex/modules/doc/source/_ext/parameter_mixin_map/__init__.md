[Master Index](../../../../../../README.md) / [Package Guide (`coraplex`)](../../../../../README.md)

# Module `coraplex.doc.source._ext.parameter_mixin_map`

- **Source:** [`coraplex/doc/source/_ext/parameter_mixin_map/__init__.py`](../../../../../../../../coraplex/doc/source/_ext/parameter_mixin_map/__init__.py) (552 lines)
- **Package / Subpackage:** `coraplex`
- **Definitions:** 13 classes, 2 top-level functions, 20 total functions/methods (19 active, 0 test-only, 1 unreferenced)

## Overview

Sphinx extension providing the `parameter-mixin-map` directive that dynamically introspects installed `coraplex` actions and `giskardpy` motion statechart nodes at doc-build time. Parses dataclass AST field declarations, section headings, behavioural mixins, and nearest MRO parameter redeclarations into embedded JSON rendered by bundled JS/CSS assets.

> **Module docstring:** A Sphinx directive, `parameter-mixin-map`, that shows which coraplex actions and
giskardpy motion statechart nodes take which parameter mixin.

The map is read from the code each time the documentation is built.

## Contents

- **Top-Level Functions:** [`add_static_directory`](#add_static_directory), [`setup`](#setup)
- **Classes:** [`ExtensionFile`](#class-extensionfile) (0 methods), [`StaticFile`](#class-staticfile) (0 methods), [`Framework`](#class-framework) (1 methods), [`ParameterTakingPackage`](#class-parametertakingpackage) (1 methods), [`ParameterDeclaration`](#class-parameterdeclaration) (2 methods), [`ParameterMixinDescription`](#class-parametermixindescription) (0 methods), [`MixinModule`](#class-mixinmodule) (5 methods), [`ActionMixinModule`](#class-actionmixinmodule) (2 methods), [`NodeMixinModule`](#class-nodemixinmodule) (1 methods), [`RedeclaredParameter`](#class-redeclaredparameter) (1 methods), [`ParameterisedClass`](#class-parameterisedclass) (1 methods), [`ParameterMixinMap`](#class-parametermixinmap) (3 methods), [`ParameterMixinMapDirective`](#class-parametermixinmapdirective) (1 methods)

## Top-Level Functions

### `add_static_directory`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/doc/source/_ext/parameter_mixin_map/__init__.py:L531-L538`](../../../../../../../../coraplex/doc/source/_ext/parameter_mixin_map/__init__.py#L531-L538) (8 LOC)

```python
def add_static_directory(app: Sphinx, config: Config) -> None
```

**Explanation:** Serve the script and the stylesheet of the extension with the documentation.

**Parameters:**
- `app`: `Sphinx` — The Sphinx application.
- `config`: `Config` — The configuration of the build.

**Returns:** `None`

**Implementation Details:**
- Key calls: `config.html_static_path.append`, `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/doc/source/_ext/parameter_mixin_map/__init__.py:549 (setup)`

### `setup`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`coraplex/doc/source/_ext/parameter_mixin_map/__init__.py:L541-L552`](../../../../../../../../coraplex/doc/source/_ext/parameter_mixin_map/__init__.py#L541-L552) (12 LOC)

```python
def setup(app: Sphinx) -> dict[str, bool]
```

**Explanation:** Sphinx extension entry point registering the `parameter-mixin-map` directive (`ParameterMixinMapDirective`), connecting `add_static_directory` on `config-inited`, attaching deferred JS (`parameter_mixin_map.js`) and CSS (`parameter_mixin_map.css`), and declaring parallel read/write safety.

**Contract (Docstring):** Register the directive and the files it needs.

**Parameters:**
- `app`: `Sphinx` — The Sphinx application.

**Returns:** `dict[str, bool]` — The parallel safety of the extension.

**Implementation Details:**
- Key calls: `app.add_css_file`, `app.add_js_file`, `app.connect`, `app.add_directive`

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Sphinx documentation extension/config hook (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

## Classes

### Class `ExtensionFile`

**Source:** [`coraplex/doc/source/_ext/parameter_mixin_map/__init__.py:L40-L53`](../../../../../../../../coraplex/doc/source/_ext/parameter_mixin_map/__init__.py#L40-L53) | **Bases:** `PathEnumeration` | **Class references:** 2 prod, 0 test

The files the extension adds to the documentation.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `StaticFile`

**Source:** [`coraplex/doc/source/_ext/parameter_mixin_map/__init__.py:L56-L62`](../../../../../../../../coraplex/doc/source/_ext/parameter_mixin_map/__init__.py#L56-L62) | **Bases:** `StrEnum` | **Class references:** 2 prod, 0 test

The files in `ExtensionFile.STATIC` that every page loads.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Framework`

**Source:** [`coraplex/doc/source/_ext/parameter_mixin_map/__init__.py:L68-L82`](../../../../../../../../coraplex/doc/source/_ext/parameter_mixin_map/__init__.py#L68-L82) | **Bases:** `StrEnum` | **Class references:** 4 prod, 0 test

The frameworks whose classes take parameter mixins.

#### `Framework.defining`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/doc/source/_ext/parameter_mixin_map/__init__.py:L77-L82`](../../../../../../../../coraplex/doc/source/_ext/parameter_mixin_map/__init__.py#L77-L82) (6 LOC)

```python
@classmethod
def defining(cls, *, defined_class: type) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `defined_class`: `type` — A class one of the frameworks defines.

**Returns:** `Self` — The framework that defines it.

**Implementation Details:**
- Key calls: `cls`, `defined_class.__module__.partition`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/doc/source/_ext/parameter_mixin_map/__init__.py:261 (MixinModule.parameter_mixins)`, `coraplex/doc/source/_ext/parameter_mixin_map/__init__.py:413 (ParameterisedClass.from_class)`

### Class `ParameterTakingPackage`

**Source:** [`coraplex/doc/source/_ext/parameter_mixin_map/__init__.py:L85-L101`](../../../../../../../../coraplex/doc/source/_ext/parameter_mixin_map/__init__.py#L85-L101) | **Bases:** `StrEnum` | **Class references:** 2 prod, 0 test

The packages that define the actions and nodes the map shows.

#### `ParameterTakingPackage.import_modules`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/doc/source/_ext/parameter_mixin_map/__init__.py:L94-L101`](../../../../../../../../coraplex/doc/source/_ext/parameter_mixin_map/__init__.py#L94-L101) (8 LOC)

```python
def import_modules(self) -> None
```

**Explanation:** Import every module of the package, so that each class it defines is a known
subclass of the mixins it inherits.

**Returns:** `None`

**Implementation Details:**
- Key calls: `pkgutil.walk_packages`, `importlib.import_module`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `coraplex/doc/source/_ext/parameter_mixin_map/__init__.py:462 (ParameterMixinMap.from_code)`

### Class `ParameterDeclaration`

**Source:** [`coraplex/doc/source/_ext/parameter_mixin_map/__init__.py:L108-L177`](../../../../../../../../coraplex/doc/source/_ext/parameter_mixin_map/__init__.py#L108-L177) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 0 test

A parameter as a class body declares it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `str` | *(required)* | The name of the dataclass field. |
| `type_hint` | `str` | *(required)* | The type hint, as written in the source. |
| `default` | `str \| None` | *(required)* | The default, as written in the source, or `None` for a required parameter. |
| `documentation` | `str` | *(required)* | The docstring below the field, or an empty string when it has none. |

#### `ParameterDeclaration.class_body_declarations`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/doc/source/_ext/parameter_mixin_map/__init__.py:L135-L161`](../../../../../../../../coraplex/doc/source/_ext/parameter_mixin_map/__init__.py#L135-L161) (27 LOC)

```python
@classmethod
@cache
def class_body_declarations(cls, *, declaring_class: type) -> list[Self]
```

**Explanation:** Cached classmethod that introspects the AST of a dataclass body (`inspect.getsource` -> `ast.parse`) and matches `ast.AnnAssign` statements against init dataclass fields in declaration order, extracting each field's `name`, unparsed `type_hint`, unparsed `default` (or `None`), and immediately following field docstring.

**Parameters:**
- `declaring_class`: `type` — A dataclass.

**Returns:** `list[Self]` — The parameters the body of *declaring_class* declares, in their order there.

**Implementation Details:**
- Key calls: `cls`, `ast.unparse`, `cls.field_docstring`, `zip`, `isinstance`, `ast.parse`, `textwrap.dedent`, `inspect.getsource`, `dataclasses.fields`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/doc/source/_ext/parameter_mixin_map/__init__.py:264 (MixinModule.parameter_mixins)`, `coraplex/doc/source/_ext/parameter_mixin_map/__init__.py:351 (RedeclaredParameter.nearest_redeclaration)`, `coraplex/doc/source/_ext/parameter_mixin_map/__init__.py:424 (ParameterisedClass.from_class)`

#### `ParameterDeclaration.field_docstring`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/doc/source/_ext/parameter_mixin_map/__init__.py:L164-L177`](../../../../../../../../coraplex/doc/source/_ext/parameter_mixin_map/__init__.py#L164-L177) (14 LOC)

```python
@staticmethod
def field_docstring(*, statement: ast.stmt | None) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `statement`: `ast.stmt | None` — The statement that follows a field declaration, or `None` when the field ends the class body.

**Returns:** `str` — The text of *statement* on one line when it is a docstring, otherwise an empty string.

**Implementation Details:**
- Key calls: `' '.join`, `statement.value.value.split`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/doc/source/_ext/parameter_mixin_map/__init__.py:155 (ParameterDeclaration.class_body_declarations)`

### Class `ParameterMixinDescription`

**Source:** [`coraplex/doc/source/_ext/parameter_mixin_map/__init__.py:L184-L212`](../../../../../../../../coraplex/doc/source/_ext/parameter_mixin_map/__init__.py#L184-L212) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

A mixin that declares parameters of actions or nodes.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `str` | *(required)* | The name of the mixin class. |
| `framework` | `Framework` | *(required)* | The framework that declares the mixin. |
| `section` | `str` | *(required)* | The heading of the section of its module that declares the mixin. |
| `documentation` | `str` | *(required)* | The docstring of the mixin, on one line. |
| `parameters` | `list[ParameterDeclaration]` | *(required)* | The parameters the mixin declares. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MixinModule`

**Source:** [`coraplex/doc/source/_ext/parameter_mixin_map/__init__.py:L216-L282`](../../../../../../../../coraplex/doc/source/_ext/parameter_mixin_map/__init__.py#L216-L282) | **Bases:** `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

A module that declares parameter mixins.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `module` | `ModuleType` | *(required)* | The module. |

#### `MixinModule.is_parameter_mixin`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/doc/source/_ext/parameter_mixin_map/__init__.py:L227-L231`](../../../../../../../../coraplex/doc/source/_ext/parameter_mixin_map/__init__.py#L227-L231) (5 LOC)

```python
@abstractmethod
def is_parameter_mixin(self, *, candidate: type) -> bool
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `candidate`: `type` — A class the module defines.

**Returns:** `bool` — Whether *candidate* is a parameter mixin.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `coraplex.doc.source._ext.parameter_mixin_map.ActionMixinModule.is_parameter_mixin`, `coraplex.doc.source._ext.parameter_mixin_map.NodeMixinModule.is_parameter_mixin`
- Intra-package callers: `coraplex/doc/source/_ext/parameter_mixin_map/__init__.py:251 (MixinModule.parameter_mixin_classes)`

#### `MixinModule.defined_classes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/doc/source/_ext/parameter_mixin_map/__init__.py:L233-L242`](../../../../../../../../coraplex/doc/source/_ext/parameter_mixin_map/__init__.py#L233-L242) (10 LOC)

```python
def defined_classes(self) -> list[type]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[type]` — The classes the module defines, in their order there.

**Implementation Details:**
- Key calls: `vars(self.module).values`, `vars`, `inspect.isclass`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/doc/source/_ext/parameter_mixin_map/__init__.py:250 (MixinModule.parameter_mixin_classes)`, `coraplex/doc/source/_ext/parameter_mixin_map/__init__.py:304 (ActionMixinModule.behaviours)`

#### `MixinModule.parameter_mixin_classes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/doc/source/_ext/parameter_mixin_map/__init__.py:L244-L252`](../../../../../../../../coraplex/doc/source/_ext/parameter_mixin_map/__init__.py#L244-L252) (9 LOC)

```python
def parameter_mixin_classes(self) -> list[type]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[type]` — The parameter mixins the module defines, in their order there.

**Implementation Details:**
- Key calls: `self.defined_classes`, `self.is_parameter_mixin`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `coraplex/doc/source/_ext/parameter_mixin_map/__init__.py:268 (MixinModule.parameter_mixins)`

#### `MixinModule.parameter_mixins`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/doc/source/_ext/parameter_mixin_map/__init__.py:L254-L269`](../../../../../../../../coraplex/doc/source/_ext/parameter_mixin_map/__init__.py#L254-L269) (16 LOC)

```python
def parameter_mixins(self) -> list[ParameterMixinDescription]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[ParameterMixinDescription]` — The parameter mixins the module defines, in their order there.

**Implementation Details:**
- Key calls: `ParameterMixinDescription`, `Framework.defining`, `self.section_heading`, `' '.join`, `inspect.getdoc(mixin).split`, `inspect.getdoc`, `ParameterDeclaration.class_body_declarations`, `self.parameter_mixin_classes`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `coraplex/doc/source/_ext/parameter_mixin_map/__init__.py:476 (ParameterMixinMap.from_code)`

#### `MixinModule.section_heading`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/doc/source/_ext/parameter_mixin_map/__init__.py:L271-L282`](../../../../../../../../coraplex/doc/source/_ext/parameter_mixin_map/__init__.py#L271-L282) (12 LOC)

```python
def section_heading(self, *, mixin: type) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `mixin`: `type` — A class the module defines.

**Returns:** `str` — The heading of the `# %%` section that declares *mixin*.

**Implementation Details:**
- Key calls: `line.removeprefix('# %%').strip`, `line.removeprefix`, `line.startswith`, `inspect.getsource(self.module).splitlines`, `inspect.getsource`, `inspect.getsourcelines`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/doc/source/_ext/parameter_mixin_map/__init__.py:262 (MixinModule.parameter_mixins)`

### Class `ActionMixinModule`

**Source:** [`coraplex/doc/source/_ext/parameter_mixin_map/__init__.py:L286-L306`](../../../../../../../../coraplex/doc/source/_ext/parameter_mixin_map/__init__.py#L286-L306) | **Bases:** `MixinModule` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

The module of the coraplex action parameter mixins, which also defines the
behaviours that actions share.

#### `ActionMixinModule.is_parameter_mixin`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/doc/source/_ext/parameter_mixin_map/__init__.py:L292-L295`](../../../../../../../../coraplex/doc/source/_ext/parameter_mixin_map/__init__.py#L292-L295) (4 LOC)

```python
def is_parameter_mixin(self, *, candidate: type) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `candidate`: `type` — A class the module defines.

**Returns:** `bool` — Whether *candidate* is a parameter mixin.

**Implementation Details:**
- Key calls: `issubclass`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.doc.source._ext.parameter_mixin_map.MixinModule.is_parameter_mixin) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.doc.source._ext.parameter_mixin_map.MixinModule.is_parameter_mixin`

#### `ActionMixinModule.behaviours`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/doc/source/_ext/parameter_mixin_map/__init__.py:L297-L306`](../../../../../../../../coraplex/doc/source/_ext/parameter_mixin_map/__init__.py#L297-L306) (10 LOC)

```python
def behaviours(self) -> list[type]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[type]` — The behaviours, partial actions that whole actions inherit, the module defines.

**Implementation Details:**
- Key calls: `self.defined_classes`, `issubclass`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/doc/source/_ext/parameter_mixin_map/__init__.py:482 (ParameterMixinMap.from_code)`

### Class `NodeMixinModule`

**Source:** [`coraplex/doc/source/_ext/parameter_mixin_map/__init__.py:L310-L316`](../../../../../../../../coraplex/doc/source/_ext/parameter_mixin_map/__init__.py#L310-L316) | **Bases:** `MixinModule` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

The module of the giskardpy motion statechart node parameter mixins.

#### `NodeMixinModule.is_parameter_mixin`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/doc/source/_ext/parameter_mixin_map/__init__.py:L315-L316`](../../../../../../../../coraplex/doc/source/_ext/parameter_mixin_map/__init__.py#L315-L316) (2 LOC)

```python
def is_parameter_mixin(self, *, candidate: type) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `candidate`: `type` — A class the module defines.

**Returns:** `bool` — Whether *candidate* is a parameter mixin.

**Implementation Details:**
- Key calls: `issubclass`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.doc.source._ext.parameter_mixin_map.MixinModule.is_parameter_mixin) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.doc.source._ext.parameter_mixin_map.MixinModule.is_parameter_mixin`

### Class `RedeclaredParameter`

**Source:** [`coraplex/doc/source/_ext/parameter_mixin_map/__init__.py:L323-L355`](../../../../../../../../coraplex/doc/source/_ext/parameter_mixin_map/__init__.py#L323-L355) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

A parameter of a mixin that a class between the mixin and a class taking it declares
again, for example with another default.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `declaring_class` | `str` | *(required)* | The name of the class that declares the parameter again. |
| `parameter` | `ParameterDeclaration` | *(required)* | The parameter as that class declares it. |

#### `RedeclaredParameter.nearest_redeclaration`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/doc/source/_ext/parameter_mixin_map/__init__.py:L340-L355`](../../../../../../../../coraplex/doc/source/_ext/parameter_mixin_map/__init__.py#L340-L355) (16 LOC)

```python
@classmethod
def nearest_redeclaration(cls, *, taking_class: type, parameter_name: str) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `taking_class`: `type` — A class that takes the parameter.
- `parameter_name`: `str` — The name of the parameter.

**Returns:** `Self` — The declaration of the parameter nearest to *taking_class* in its method resolution order.

**Implementation Details:**
- Key calls: `next`, `cls`, `dataclasses.is_dataclass`, `ParameterDeclaration.class_body_declarations`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/doc/source/_ext/parameter_mixin_map/__init__.py:428 (ParameterisedClass.from_class)`

### Class `ParameterisedClass`

**Source:** [`coraplex/doc/source/_ext/parameter_mixin_map/__init__.py:L359-L434`](../../../../../../../../coraplex/doc/source/_ext/parameter_mixin_map/__init__.py#L359-L434) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

An action or a motion statechart node, with the parameter mixins it takes.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `str` | *(required)* | The name of the class. |
| `framework` | `Framework` | *(required)* | The framework that defines the class. |
| `defining_module` | `str` | *(required)* | The last component of the name of the module that defines the class. |
| `parameter_mixins` | `list[str]` | *(required)* | The names of the parameter mixins the class takes. |
| `behaviours` | `list[str]` | *(required)* | The names of the behaviours the class inherits. |
| `redeclared_parameters` | `list[RedeclaredParameter]` | *(required)* | The parameters of its mixins that are declared again on the way to the class. |

#### `ParameterisedClass.from_class`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/doc/source/_ext/parameter_mixin_map/__init__.py:L395-L434`](../../../../../../../../coraplex/doc/source/_ext/parameter_mixin_map/__init__.py#L395-L434) (40 LOC)

```python
@classmethod
def from_class(cls, *, taking_class: type, parameter_mixins: list[type], behaviours: list[type]) -> Self
```

**Explanation:** Constructs a `ParameterisedClass` record for a concrete action or motion node `taking_class` by recording its framework, defining module leaf name, inherited `parameter_mixins` and `behaviours`, and any `redeclared_parameters` whose nearest dataclass MRO declaration differs from the originating mixin.

**Parameters:**
- `taking_class`: `type` — An action or node.
- `parameter_mixins`: `list[type]` — Every parameter mixin.
- `behaviours`: `list[type]` — Every behaviour.

**Returns:** `Self` — *taking_class* with the parameter mixins and behaviours it inherits.

**Implementation Details:**
- Key calls: `cls`, `Framework.defining`, `taking_class.__module__.rpartition`, `issubclass`, `ParameterDeclaration.class_body_declarations`, `RedeclaredParameter.nearest_redeclaration`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/doc/source/_ext/parameter_mixin_map/__init__.py:479 (ParameterMixinMap.from_code)`

### Class `ParameterMixinMap`

**Source:** [`coraplex/doc/source/_ext/parameter_mixin_map/__init__.py:L441-L508`](../../../../../../../../coraplex/doc/source/_ext/parameter_mixin_map/__init__.py#L441-L508) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

Which actions and nodes take which parameter mixin.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `parameter_mixins` | `list[ParameterMixinDescription]` | *(required)* | The coraplex parameter mixins, followed by the giskardpy ones. |
| `classes` | `list[ParameterisedClass]` | *(required)* | The concrete actions and nodes that take at least one parameter mixin. |

#### `ParameterMixinMap.from_code`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/doc/source/_ext/parameter_mixin_map/__init__.py:L457-L488`](../../../../../../../../coraplex/doc/source/_ext/parameter_mixin_map/__init__.py#L457-L488) (32 LOC)

```python
@classmethod
def from_code(cls) -> Self
```

**Explanation:** Builds the live `ParameterMixinMap` for documentation by importing every module under `coraplex.robot_plans.actions`, `giskardpy.motion_statechart.tasks`, and `giskardpy.motion_statechart.monitors`, collecting all `ParameterMixin` classes from `coraplex` and `giskardpy`, discovering every non-abstract concrete subclass via `recursive_subclasses`, and assembling sorted `ParameterisedClass` metadata.

**Returns:** `Self` — The map of the code that is installed.

**Implementation Details:**
- Key calls: `cls`, `module.parameter_mixins`, `ParameterisedClass.from_class`, `action_module.behaviours`, `sorted`, `recursive_subclasses`, `cls.is_shown`, `module.parameter_mixin_classes`, `NodeMixinModule`, `ActionMixinModule` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/doc/source/_ext/parameter_mixin_map/__init__.py:526 (ParameterMixinMapDirective.run)`

#### `ParameterMixinMap.is_shown`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/doc/source/_ext/parameter_mixin_map/__init__.py:L491-L502`](../../../../../../../../coraplex/doc/source/_ext/parameter_mixin_map/__init__.py#L491-L502) (12 LOC)

```python
@staticmethod
def is_shown(*, candidate: type) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `candidate`: `type` — A class that inherits a parameter mixin.

**Returns:** `bool` — Whether *candidate* is a concrete action or node of one of the `ParameterTakingPackage`.

**Implementation Details:**
- Key calls: `candidate.__module__.startswith`, `tuple`, `inspect.isabstract`, `candidate.__name__.startswith`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/doc/source/_ext/parameter_mixin_map/__init__.py:472 (ParameterMixinMap.from_code)`

#### `ParameterMixinMap.to_json`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/doc/source/_ext/parameter_mixin_map/__init__.py:L504-L508`](../../../../../../../../coraplex/doc/source/_ext/parameter_mixin_map/__init__.py#L504-L508) (5 LOC)

```python
def to_json(self) -> str
```

**Explanation:** Serializes this instance into a JSON-compatible dictionary representation.

**Returns:** `str` — The map as JSON that can be embedded in a `script` element.

**Implementation Details:**
- Key calls: `json.dumps(dataclasses.asdict(self)).replace`, `json.dumps`, `dataclasses.asdict`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/doc/source/_ext/parameter_mixin_map/__init__.py:526 (ParameterMixinMapDirective.run)`

### Class `ParameterMixinMapDirective`

**Source:** [`coraplex/doc/source/_ext/parameter_mixin_map/__init__.py:L514-L528`](../../../../../../../../coraplex/doc/source/_ext/parameter_mixin_map/__init__.py#L514-L528) | **Bases:** `SphinxDirective` | **Class references:** 1 prod, 0 test

Renders the `ParameterMixinMap` of the code the documentation is built from.

#### `ParameterMixinMapDirective.run`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`coraplex/doc/source/_ext/parameter_mixin_map/__init__.py:L519-L528`](../../../../../../../../coraplex/doc/source/_ext/parameter_mixin_map/__init__.py#L519-L528) (10 LOC)

```python
def run(self) -> list[nodes.Node]
```

**Explanation:** Render the map as raw HTML, read from the code on every build, so it never shows
mixins the code no longer has.

**Returns:** `list[nodes.Node]` — Returns `[nodes.raw('', markup, format='html')]`.

**Implementation Details:**
- Key calls: `nodes.raw`, `Template(ExtensionFile.MARKUP.read_text()).substitute`, `Template`, `ExtensionFile.MARKUP.read_text`, `ParameterMixinMap.from_code().to_json`, `ParameterMixinMap.from_code`, `self.env.note_reread`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
