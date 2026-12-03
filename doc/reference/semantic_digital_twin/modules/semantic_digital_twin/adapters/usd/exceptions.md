[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.adapters.usd.exceptions`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/exceptions.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/exceptions.py) (241 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 8 classes, 0 top-level functions, 14 total functions/methods (14 active, 0 test-only, 0 unreferenced)

## Overview

Defines eight USD parsing exceptions covering unsupported joint/geometry types, missing child bodies, unread physics joints, and scaled or cross-boundary component joints.

## Contents

- **Classes:** [`UnsupportedUSDPhysicsJointTypeError`](#class-unsupportedusdphysicsjointtypeerror) (2 methods), [`USDPhysicsJointMissingChildBodyError`](#class-usdphysicsjointmissingchildbodyerror) (2 methods), [`UnsupportedUSDGeometryTypeError`](#class-unsupportedusdgeometrytypeerror) (2 methods), [`UnsupportedUSDComponentSceneError`](#class-unsupportedusdcomponentsceneerror) (0 methods), [`UnreadUSDPhysicsJointsError`](#class-unreadusdphysicsjointserror) (2 methods), [`USDJointChildIsComponentError`](#class-usdjointchildiscomponenterror) (2 methods), [`USDJointLinkOutsideComponentError`](#class-usdjointlinkoutsidecomponenterror) (2 methods), [`ScaledArticulatedUSDComponentError`](#class-scaledarticulatedusdcomponenterror) (2 methods)

## Classes

### Class `UnsupportedUSDPhysicsJointTypeError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/exceptions.py:L10-L43`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/exceptions.py#L10-L43) | **Bases:** `ParsingError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when a stage contains a physics joint of a type this parser does not build a
Connection for.

Silently skipping it would build a World missing whatever link that joint's body1 is
the only connection to.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `joint_path` | `str` | `field(kw_only=True)` | The unsupported joint prim's stage path. |
| `joint_type` | `str` | `field(kw_only=True)` | The unsupported joint prim's USD type name. |
| `supported_types` | `list[str]` | `field(kw_only=True, default_factory=list)` | The joint types that can be mapped to connections. |

#### `UnsupportedUSDPhysicsJointTypeError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/exceptions.py:L34-L38`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/exceptions.py#L34-L38) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.exceptions.ParsingError.error_message`, `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnsupportedUSDPhysicsJointTypeError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/exceptions.py:L40-L43`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/exceptions.py#L40-L43) (4 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Implementation Details:**
- Key calls: `', '.join`, `sorted`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.exceptions.ParsingError.suggest_correction`, `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `USDPhysicsJointMissingChildBodyError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/exceptions.py:L47-L69`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/exceptions.py#L47-L69) | **Bases:** `ParsingError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when a physics joint's `body1` relationship (its child link) has no target.

Unlike `body0`, where an unset target is the USD convention for "the stage's own
root frame", `body1` has no such meaning here - every joint is expected to connect
a link into the world, so a joint with no child leaves nothing to build a Connection
to.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `joint_path` | `str` | `field(kw_only=True)` | The joint prim's stage path. |

#### `USDPhysicsJointMissingChildBodyError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/exceptions.py:L62-L66`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/exceptions.py#L62-L66) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.exceptions.ParsingError.error_message`, `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `USDPhysicsJointMissingChildBodyError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/exceptions.py:L68-L69`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/exceptions.py#L68-L69) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.exceptions.ParsingError.suggest_correction`, `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UnsupportedUSDGeometryTypeError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/exceptions.py:L73-L106`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/exceptions.py#L73-L106) | **Bases:** `ParsingError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when a stage contains a renderable geometric primitive
(`pxr.UsdGeom.Gprim`) of a type this parser does not build a Shape for.

Silently skipping it would build a World missing that piece of a link's geometry,
the same way silently skipping an unsupported joint would build one missing a link.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `prim_path` | `str` | `field(kw_only=True)` | The unsupported geometry prim's stage path. |
| `geometry_type` | `str` | `field(kw_only=True)` | The unsupported geometry prim's USD type name. |
| `supported_types` | `list[str]` | `field(kw_only=True, default_factory=list)` | The geometry types that can be mapped to shapes. |

#### `UnsupportedUSDGeometryTypeError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/exceptions.py:L97-L101`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/exceptions.py#L97-L101) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.exceptions.ParsingError.error_message`, `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnsupportedUSDGeometryTypeError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/exceptions.py:L103-L106`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/exceptions.py#L103-L106) (4 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Implementation Details:**
- Key calls: `', '.join`, `sorted`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.exceptions.ParsingError.suggest_correction`, `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UnsupportedUSDComponentSceneError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/exceptions.py:L110-L115`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/exceptions.py#L110-L115) | **Bases:** `ParsingError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 0 test

Raised when a valid USD scene holds something
`semantic_digital_twin.adapters.usd.parser.USDComponentParser` does not read
yet.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `UnreadUSDPhysicsJointsError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/exceptions.py:L119-L141`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/exceptions.py#L119-L141) | **Bases:** `UnsupportedUSDComponentSceneError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a scene has physics joints outside every component, such as a door
hinged to a wall.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `joint_paths` | `list[str]` | *(required)* | The stage paths of the physics joint prims, at least one. |

#### `UnreadUSDPhysicsJointsError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/exceptions.py:L130-L135`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/exceptions.py#L130-L135) (6 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.exceptions.ParsingError.error_message`, `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnreadUSDPhysicsJointsError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/exceptions.py:L137-L141`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/exceptions.py#L137-L141) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.exceptions.ParsingError.suggest_correction`, `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `USDJointChildIsComponentError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/exceptions.py:L145-L173`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/exceptions.py#L145-L173) | **Bases:** `UnsupportedUSDComponentSceneError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when the `body1` of a physics joint inside a component is the component
itself, such as a door asset hinged to the world.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `joint_path` | `str` | *(required)* | The stage path of the physics joint prim. |
| `component_path` | `str` | *(required)* | The stage path of the component prim. |

#### `USDJointChildIsComponentError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/exceptions.py:L161-L167`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/exceptions.py#L161-L167) (7 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.exceptions.ParsingError.error_message`, `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `USDJointChildIsComponentError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/exceptions.py:L169-L173`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/exceptions.py#L169-L173) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.exceptions.ParsingError.suggest_correction`, `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `USDJointLinkOutsideComponentError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/exceptions.py:L177-L210`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/exceptions.py#L177-L210) | **Bases:** `UnsupportedUSDComponentSceneError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a physics joint inside a component connects a link outside that
component, such as a drawer whose slide belongs to another component.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `joint_path` | `str` | *(required)* | The stage path of the physics joint prim. |
| `component_path` | `str` | *(required)* | The stage path of the component holding the joint. |
| `link_path` | `str` | *(required)* | The stage path of the root prim of the link outside the component. |

#### `USDJointLinkOutsideComponentError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/exceptions.py:L198-L204`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/exceptions.py#L198-L204) (7 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.exceptions.ParsingError.error_message`, `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `USDJointLinkOutsideComponentError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/exceptions.py:L206-L210`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/exceptions.py#L206-L210) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.exceptions.ParsingError.suggest_correction`, `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `ScaledArticulatedUSDComponentError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/exceptions.py:L214-L241`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/exceptions.py#L214-L241) | **Bases:** `UnsupportedUSDComponentSceneError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a link a physics joint inside a component connects is scaled, by its own
transform or an ancestor's, such as in a scene exported in centimetres.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `joint_path` | `str` | *(required)* | The stage path of the physics joint prim. |
| `scaled_prim_path` | `str` | *(required)* | The stage path of the root prim of the scaled link. |

#### `ScaledArticulatedUSDComponentError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/exceptions.py:L230-L235`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/exceptions.py#L230-L235) (6 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.exceptions.ParsingError.error_message`, `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `ScaledArticulatedUSDComponentError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/exceptions.py:L237-L241`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/exceptions.py#L237-L241) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.exceptions.ParsingError.suggest_correction`, `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
