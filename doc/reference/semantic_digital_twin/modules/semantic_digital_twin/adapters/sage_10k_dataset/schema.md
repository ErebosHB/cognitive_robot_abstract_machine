[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.adapters.sage_10k_dataset.schema`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py) (1024 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 12 classes, 0 top-level functions, 30 total functions/methods (30 active, 0 test-only, 0 unreferenced)

## Overview

Defines the SAGE-10k JSON scene schema dataclasses (`Sage10kScene`, `Sage10kRoom`, `Sage10kWall`, `Sage10kDoor`, `Sage10kObject`, etc.) and their `create_in_world`/`create_world` builders with UV-projected textures, handles, hinges, and semantic annotations.

> **Module docstring:** The scenes of the SAGE-10k dataset as its JSON files describe them, and building worlds
from them.

## Contents

- **Classes:** [`Sage10kBase`](#class-sage10kbase) (0 methods), [`Sage10kWithID`](#class-sage10kwithid) (1 methods), [`HasXYZ`](#class-hasxyz) (2 methods), [`Sage10kRotation`](#class-sage10krotation) (1 methods), [`Sage10kPosition`](#class-sage10kposition) (0 methods), [`Sage10kSize`](#class-sage10ksize) (5 methods), [`Sage10kPhysicallyBasedRendering`](#class-sage10kphysicallybasedrendering) (2 methods), [`Sage10kWall`](#class-sage10kwall) (4 methods), [`Sage10kObject`](#class-sage10kobject) (3 methods), [`Sage10kDoor`](#class-sage10kdoor) (5 methods), [`Sage10kRoom`](#class-sage10kroom) (4 methods), [`Sage10kScene`](#class-sage10kscene) (3 methods)

## Classes

### Class `Sage10kBase`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:L58-L71`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py#L58-L71) | **Bases:** `SubclassJSONSerializer` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 0 test

Base class for all classes of the Sage 10k dataset.

These objects are serialized with JSON in a layout*.json and behave a bit different than the SubClassJSONSerializer
of KRROOD asserts. The data of Sage10k does not support polymorphism and hence does not give any column that
specifies their type. The JSON interface therefore just hard codes the type the referenced data should have.
Use with care.

> **Important:**

    All subclasses of Sage10kBase are only to load the data from the Sage 10k dataset.
    Do not use them for anything else.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Sage10kWithID`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:L75-L101`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py#L75-L101) | **Bases:** `Sage10kBase` | **Decorators:** `@dataclass` | **Class references:** 5 prod, 0 test

Base class for Sage10k classes that have an id.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `id` | `str` | *(required)* | Unique identifier used to reference this object in many-to-one like relationships. |

#### `Sage10kWithID.create_in_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:L85-L101`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py#L85-L101) (17 LOC)

```python
def create_in_world(self, world: World, directory: Path, parent: KinematicStructureEntity, **kwargs) -> WorldEntity
```

**Explanation:** Create the object in the world by getting its geometry from the provided
information. Spawn bodies, regions, connections, and semantic annotations.

**Parameters:**
- `world`: `World` — The world to create the instances in.
- `directory`: `Path` — The directory where the `layout*.json` and all its referenced files are found.
- `parent`: `KinematicStructureEntity` — The parent of the newly created entities
- `**kwargs`

**Returns:** `WorldEntity` — The relevant created body

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (4 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 0)
- Overridden by: `semantic_digital_twin.adapters.sage_10k_dataset.schema.Sage10kWall.create_in_world`, `semantic_digital_twin.adapters.sage_10k_dataset.schema.Sage10kObject.create_in_world`, `semantic_digital_twin.adapters.sage_10k_dataset.schema.Sage10kDoor.create_in_world`, `semantic_digital_twin.adapters.sage_10k_dataset.schema.Sage10kRoom.create_in_world`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:867 (Sage10kRoom.create_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:859 (Sage10kRoom.create_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:911 (Sage10kRoom.create_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:1018 (Sage10kScene.create_world)`

### Class `HasXYZ`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:L105-L124`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py#L105-L124) | **Bases:** `Sage10kBase` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

Parent for Sage10ks position and orientation to deduplicate the code.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `x` | `float` | *(required)* |  |
| `y` | `float` | *(required)* |  |
| `z` | `float` | *(required)* |  |

#### `HasXYZ.to_json`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:L114-L120`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py#L114-L120) (7 LOC)

```python
def to_json(self, **kwargs) -> dict[str, Any]
```

**Explanation:** Serializes this instance into a JSON-compatible dictionary representation.

**Parameters:**
- `**kwargs` — Keyword arguments to hand on to the `to_json` calls for the values this object holds.

**Returns:** `dict[str, Any]` — The JSON dict

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().to_json`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.SubclassJSONSerializer.to_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer.to_json`

#### `HasXYZ._from_json`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:L123-L124`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py#L123-L124) (2 LOC)

```python
@classmethod
def _from_json(cls, *, data: dict[str, Any], **kwargs) -> Self
```

**Explanation (Inherited from `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`):** Create an instance from a json dict.

This method is called from the from_json method after the correct subclass is
determined and should be overwritten by the subclass.

Deserializes and reconstructs an instance from a JSON dictionary payload.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON dict
- `**kwargs` — Additional keyword arguments to pass to the constructor of the subclass.

**Returns:** `Self` — The deserialized object

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:277 (Sage10kWall._from_json)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:276 (Sage10kWall._from_json)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:523 (Sage10kObject._from_json)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:522 (Sage10kObject._from_json)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:934 (Sage10kRoom._from_json)`

### Class `Sage10kRotation`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:L128-L141`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py#L128-L141) | **Bases:** `HasXYZ` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

Rotations in the Sage 10k world.

The format is roll(x), pitch (y), and yaw (z). They are given in degrees.

#### `Sage10kRotation.as_roll_pitch_yaw_in_radians`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:L135-L141`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py#L135-L141) (7 LOC)

```python
def as_roll_pitch_yaw_in_radians(self) -> tuple[float, float, float]
```

**Explanation:** Converts the degree-valued `(x, y, z)` Euler angles of a `Sage10kRotation` into a `(roll, pitch, yaw)` tuple in radians.

**Returns:** `tuple[float, float, float]`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:442 (Sage10kObject.create_in_world)`

### Class `Sage10kPosition`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:L145-L150`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py#L145-L150) | **Bases:** `HasXYZ` | **Decorators:** `@dataclass` | **Class references:** 8 prod, 0 test

Position of an entity in a Sage10k scene.

It seems to always be global

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Sage10kSize`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:L154-L196`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py#L154-L196) | **Bases:** `Sage10kBase` | **Decorators:** `@dataclass` | **Class references:** 4 prod, 0 test

The scale of an object.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `height` | `float` | *(required)* | Scale in z. |
| `length` | `float` | *(required)* | Scale in y. |
| `width` | `float` | *(required)* | Scale in x. |

#### `Sage10kSize.x`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:L175-L176`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py#L175-L176) (2 LOC)

```python
@property
def x(self) -> float
```

**Explanation:** Read-only property aliasing `self.width` as the X-axis dimension of a `Sage10kSize`.

**Returns:** `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 10, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:799 (Sage10kRoom._create_floor)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:805 (Sage10kRoom._create_floor)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:809 (Sage10kRoom._create_floor)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:821 (Sage10kRoom._create_floor)`

#### `Sage10kSize.y`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:L179-L180`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py#L179-L180) (2 LOC)

```python
@property
def y(self) -> float
```

**Explanation:** Read-only property aliasing `self.length` as the Y-axis dimension of a `Sage10kSize`.

**Returns:** `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 8, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:799 (Sage10kRoom._create_floor)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:805 (Sage10kRoom._create_floor)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:810 (Sage10kRoom._create_floor)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:821 (Sage10kRoom._create_floor)`

#### `Sage10kSize.z`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:L183-L184`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py#L183-L184) (2 LOC)

```python
@property
def z(self) -> float
```

**Explanation:** Read-only property aliasing `self.height` as the Z-axis dimension of a `Sage10kSize`.

**Returns:** `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (4 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 0)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:119 (HasXYZ.to_json)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:140 (Sage10kRotation.as_roll_pitch_yaw_in_radians)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:441 (Sage10kObject.create_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:815 (Sage10kRoom._create_floor)`

#### `Sage10kSize.to_json`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:L186-L192`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py#L186-L192) (7 LOC)

```python
def to_json(self, **kwargs) -> dict[str, Any]
```

**Explanation:** Serializes this instance into a JSON-compatible dictionary representation.

**Parameters:**
- `**kwargs` — Keyword arguments to hand on to the `to_json` calls for the values this object holds.

**Returns:** `dict[str, Any]` — The JSON dict

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().to_json`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.SubclassJSONSerializer.to_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer.to_json`

#### `Sage10kSize._from_json`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:L195-L196`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py#L195-L196) (2 LOC)

```python
@classmethod
def _from_json(cls, *, data: dict[str, Any], **kwargs) -> Self
```

**Explanation (Inherited from `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`):** Create an instance from a json dict.

This method is called from the from_json method after the correct subclass is
determined and should be overwritten by the subclass.

Deserializes and reconstructs an instance from a JSON dictionary payload.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON dict
- `**kwargs` — Additional keyword arguments to pass to the constructor of the subclass.

**Returns:** `Self` — The deserialized object

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:524 (Sage10kObject._from_json)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:933 (Sage10kRoom._from_json)`

### Class `Sage10kPhysicallyBasedRendering`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:L200-L223`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py#L200-L223) | **Bases:** `SubclassJSONSerializer` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

Parameters for super realistic renderers.

Currently, we have no use of this in CRAM, but the information is provided by the
dataset anyway. This data is ignored when `Sage10kScene.create_world` is called but
parsed from the JSON information.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `metallic` | `float` | *(required)* |  |
| `roughness` | `float` | *(required)* |  |

#### `Sage10kPhysicallyBasedRendering.to_json`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:L212-L217`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py#L212-L217) (6 LOC)

```python
def to_json(self, **kwargs) -> dict[str, Any]
```

**Explanation:** Serializes this instance into a JSON-compatible dictionary representation.

**Parameters:**
- `**kwargs` — Keyword arguments to hand on to the `to_json` calls for the values this object holds.

**Returns:** `dict[str, Any]` — The JSON dict

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().to_json`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.SubclassJSONSerializer.to_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer.to_json`

#### `Sage10kPhysicallyBasedRendering._from_json`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:L220-L223`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py#L220-L223) (4 LOC)

```python
@classmethod
def _from_json(cls, *, data: dict[str, Any], **kwargs) -> Sage10kPhysicallyBasedRendering
```

**Explanation (Inherited from `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`):** Create an instance from a json dict.

This method is called from the from_json method after the correct subclass is
determined and should be overwritten by the subclass.

Deserializes and reconstructs an instance from a JSON dictionary payload.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON dict
- `**kwargs` — Additional keyword arguments to pass to the constructor of the subclass.

**Returns:** `Sage10kPhysicallyBasedRendering` — The deserialized object

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:525 (Sage10kObject._from_json)`

### Class `Sage10kWall`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:L227-L352`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py#L227-L352) | **Bases:** `Sage10kWithID` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 0 test

Description of a wall for a room.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `start_point` | `Sage10kPosition` | *(required)* | The start point of the wall.  Only x and y matter. |
| `end_point` | `Sage10kPosition` | *(required)* | The end point of the wall.  Only x and y matter. |
| `material` | `str` | *(required)* | The wall materials filename found in the `materials` folder. |
| `height` | `float` | *(required)* | The height of the wall. |
| `thickness` | `float` | *(required)* | The thickness of the wall. |

#### `Sage10kWall.to_json`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:L261-L270`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py#L261-L270) (10 LOC)

```python
def to_json(self, **kwargs) -> dict[str, Any]
```

**Explanation:** Serializes this instance into a JSON-compatible dictionary representation.

**Parameters:**
- `**kwargs` — Keyword arguments to hand on to the `to_json` calls for the values this object holds.

**Returns:** `dict[str, Any]` — The JSON dict

**Implementation Details:**
- Recursive implementation.
- Delegates partially to `super()`.
- Key calls: `super().to_json`, `super`, `to_json`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.SubclassJSONSerializer.to_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer.to_json`

#### `Sage10kWall._from_json`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:L273-L281`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py#L273-L281) (9 LOC)

```python
@classmethod
def _from_json(cls, *, data: dict[str, Any], **kwargs) -> Sage10kWall
```

**Explanation (Inherited from `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`):** Create an instance from a json dict.

This method is called from the from_json method after the correct subclass is
determined and should be overwritten by the subclass.

Deserializes and reconstructs an instance from a JSON dictionary payload.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON dict
- `**kwargs` — Additional keyword arguments to pass to the constructor of the subclass.

**Returns:** `Sage10kWall` — The deserialized object

**Implementation Details:**
- Key calls: `cls`, `Sage10kPosition._from_json`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:939 (Sage10kRoom._from_json)`

#### `Sage10kWall.wall_length_and_yaw`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:L284-L299`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py#L284-L299) (16 LOC)

```python
@property
def wall_length_and_yaw(self) -> tuple[float, float]
```

**Explanation:** `Wall.create_with_new_body_in_world`.

**Returns:** `tuple[float, float]` — The length of the wall and the yaw that can be used for creating it with

**Implementation Details:**
- Key calls: `assert_never`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 1, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:302 (Sage10kWall.create_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:335 (Sage10kWall.create_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:624 (Sage10kDoor.create_in_world)`

#### `Sage10kWall.create_in_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:L301-L352`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py#L301-L352) (52 LOC)

```python
def create_in_world(self, world: World, directory: Path, parent: Body) -> Wall
```

**Explanation:** Creates a textured `Wall` semantic annotation and body in `world` from `self.start_point`, `self.end_point`, `thickness`, and `height`. It computes midpoint and yaw, spawns the wall body, projects UV texture coordinates along the X axis using `Mesh.project_texture_coordinates`, and assigns the textured mesh to both `collision` and `visual`.

**Inherited Contract (`semantic_digital_twin.adapters.sage_10k_dataset.schema.Sage10kWithID.create_in_world`):** Create the object in the world by getting its geometry from the provided
information. Spawn bodies, regions, connections, and semantic annotations.

**Parameters:**
- `world`: `World` — The world to create the instances in.
- `directory`: `Path` — The directory where the `layout*.json` and all its referenced files are found.
- `parent`: `Body` — The parent of the newly created entities

**Returns:** `Wall` — The relevant created body

**Implementation Details:**
- Key calls: `ShapeCollection`, `Mesh.from_trimesh`, `HomogeneousTransformationMatrix`, `str`, `Mesh.project_texture_coordinates`, `np.array`, `world.modify_world`, `Wall.create_with_new_body_in_world`, `HomogeneousTransformationMatrix.from_xyz_rpy`, `Scale`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (4 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 0)
- Overrides: `semantic_digital_twin.adapters.sage_10k_dataset.schema.Sage10kWithID.create_in_world`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:867 (Sage10kRoom.create_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:859 (Sage10kRoom.create_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:911 (Sage10kRoom.create_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:1018 (Sage10kScene.create_world)`

### Class `Sage10kObject`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:L356-L528`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py#L356-L528) | **Bases:** `Sage10kWithID` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

Like a Body, but from Sage10k.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `room_id` | `str` | *(required)* | The room id where this object occurs in. |
| `type` | `str` | *(required)* | The type of the object as one word. |
| `description` | `str` | *(required)* | A textual description of the object. |
| `source` | `str` | *(required)* | Always generation. |
| `source_id` | `str` | *(required)* | The prefix of the filenames in the objects folder that related to this object. |
| `place_id` | `str` | *(required)* | Either the id of the room, wall or floor. |
| `place_guidance` | `str` | *(required)* | A textual description of the place where the object is located. |
| `mass` | `float` | *(required)* | The weight of the object in kilograms. |
| `position` | `Sage10kPosition` | *(required)* | The global position of the object. |
| `rotation` | `Sage10kRotation` | *(required)* | The orientation of the object. |
| `dimensions` | `Sage10kSize` | *(required)* | The scale of the object.  This seems to be already incorporated in the meshes themselves, so dont use it. |
| `pbr_parameters` | `Sage10kPhysicallyBasedRendering` | *(required)* | Physical rendering parameters.  Currently unused |

#### `Sage10kObject.create_in_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:L425-L484`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py#L425-L484) (60 LOC)

```python
def create_in_world(self, world: World, directory: Path, parent: KinematicStructureEntity, **kwargs) -> Body
```

**Explanation:** Loads a SAGE-10k object `.ply` mesh and companion `_texture.png` into a new `Body` at `(position, rotation)`, attaching it to `parent` via a `FixedConnection` if `place_id` is `'floor'`/`'wall'` or a `Connection6DoF` otherwise, and adds a `NaturalLanguageWithTypeDescription` semantic annotation.

**Inherited Contract (`semantic_digital_twin.adapters.sage_10k_dataset.schema.Sage10kWithID.create_in_world`):** Create the object in the world by getting its geometry from the provided
information. Spawn bodies, regions, connections, and semantic annotations.

**Parameters:**
- `world`: `World` — The world to create the instances in.
- `directory`: `Path` — The directory where the `layout*.json` and all its referenced files are found.
- `parent`: `KinematicStructureEntity` — The parent of the newly created entities
- `**kwargs`

**Returns:** `Body` — The relevant created body

**Implementation Details:**
- Key calls: `world.modify_world`, `world.add_semantic_annotation`, `NaturalLanguageWithTypeDescription`, `connection_type.create_with_dofs`, `world.add_body`, `world.add_connection`, `ShapeCollection`, `Mesh.from_ply_file`, `str`, `HomogeneousTransformationMatrix.from_xyz_rpy` (+3 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (4 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 0)
- Overrides: `semantic_digital_twin.adapters.sage_10k_dataset.schema.Sage10kWithID.create_in_world`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:867 (Sage10kRoom.create_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:859 (Sage10kRoom.create_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:911 (Sage10kRoom.create_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:1018 (Sage10kScene.create_world)`

#### `Sage10kObject.to_json`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:L486-L502`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py#L486-L502) (17 LOC)

```python
def to_json(self, **kwargs) -> dict[str, Any]
```

**Explanation:** Serializes this instance into a JSON-compatible dictionary representation.

**Parameters:**
- `**kwargs` — Keyword arguments to hand on to the `to_json` calls for the values this object holds.

**Returns:** `dict[str, Any]` — The JSON dict

**Implementation Details:**
- Recursive implementation.
- Delegates partially to `super()`.
- Key calls: `super().to_json`, `super`, `to_json`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.SubclassJSONSerializer.to_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer.to_json`

#### `Sage10kObject._from_json`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:L505-L528`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py#L505-L528) (24 LOC)

```python
@classmethod
def _from_json(cls, *, data: dict[str, Any], **kwargs) -> Sage10kObject
```

**Explanation (Inherited from `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`):** Create an instance from a json dict.

This method is called from the from_json method after the correct subclass is
determined and should be overwritten by the subclass.

Deserializes and reconstructs an instance from a JSON dictionary payload.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON dict
- `**kwargs` — Additional keyword arguments to pass to the constructor of the subclass.

**Returns:** `Sage10kObject` — The deserialized object

**Implementation Details:**
- Key calls: `cls`, `Sage10kPosition._from_json`, `Sage10kRotation._from_json`, `Sage10kSize._from_json`, `Sage10kPhysicallyBasedRendering._from_json`, `isinstance`, `json.dumps`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:937 (Sage10kRoom._from_json)`

### Class `Sage10kDoor`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:L532-L740`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py#L532-L740) | **Bases:** `Sage10kWithID` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

A door of a wall in Sage10k.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `wall_id` | `str` | *(required)* | Id of the wall where the door should be created on. |
| `position_on_wall` | `float` | *(required)* | Position on wall w.  r. t. its starting point as percentage of the wall length. |
| `width` | `float` | *(required)* | Width of the door in meters. |
| `height` | `float` | *(required)* | Height of the door in meters. |
| `door_type` | `str` | *(required)* | Type of the door. |
| `opens_inward` | `bool` | *(required)* | Rather it opens to the inside of the room or the outside. |
| `opening` | `bool` | *(required)* | No idea. |
| `door_material` | `str` | *(required)* | The door materials filename found in the `materials` folder. |

#### `Sage10kDoor.to_json`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:L579-L591`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py#L579-L591) (13 LOC)

```python
def to_json(self, **kwargs) -> dict[str, Any]
```

**Explanation:** Serializes this instance into a JSON-compatible dictionary representation.

**Parameters:**
- `**kwargs` — Keyword arguments to hand on to the `to_json` calls for the values this object holds.

**Returns:** `dict[str, Any]` — The JSON dict

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().to_json`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.SubclassJSONSerializer.to_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer.to_json`

#### `Sage10kDoor._from_json`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:L594-L605`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py#L594-L605) (12 LOC)

```python
@classmethod
def _from_json(cls, *, data: dict[str, Any], **kwargs) -> Sage10kDoor
```

**Explanation (Inherited from `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`):** Create an instance from a json dict.

This method is called from the from_json method after the correct subclass is
determined and should be overwritten by the subclass.

Deserializes and reconstructs an instance from a JSON dictionary payload.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON dict
- `**kwargs` — Additional keyword arguments to pass to the constructor of the subclass.

**Returns:** `Sage10kDoor` — The deserialized object

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:940 (Sage10kRoom._from_json)`

#### `Sage10kDoor.create_in_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:L607-L671`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py#L607-L671) (65 LOC)

```python
def create_in_world(self, world: World, directory: Path, parent: KinematicStructureEntity, sage_10k_wall: Sage10kWall, wall_annotation: Wall, **kwargs) -> Door
```

**Explanation:** Spawns a `DoorWithType` on `sage_10k_wall` at `self.position_on_wall`, applies UV-projected door textures, registers the door's `entry_way` on `wall_annotation`, and calls `_create_handle_in_world` and `_create_hinge_in_world` to add the handle and hinge joint.

**Contract (Docstring):** The parent must always be the wall body.

**Parameters:**
- `world`: `World` — The world to create the instances in.
- `directory`: `Path` — The directory where the `layout*.json` and all its referenced files are found.
- `parent`: `KinematicStructureEntity` — The parent of the newly created entities
- `sage_10k_wall`: `Sage10kWall` — The sage 10k wall that is referenced by `self.wall_id`.
- `wall_annotation`: `Wall` — The wall annotation created in `world` before this call.
- `**kwargs`

**Returns:** `Door` — The relevant created body

**Implementation Details:**
- Key calls: `self._create_hinge_in_world`, `self._create_handle_in_world`, `world.modify_world`, `wall_annotation.add`, `ShapeCollection`, `Mesh.from_trimesh`, `HomogeneousTransformationMatrix`, `str`, `Mesh.project_texture_coordinates`, `np.array` (+4 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (4 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 0)
- Overrides: `semantic_digital_twin.adapters.sage_10k_dataset.schema.Sage10kWithID.create_in_world`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:867 (Sage10kRoom.create_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:859 (Sage10kRoom.create_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:911 (Sage10kRoom.create_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:1018 (Sage10kScene.create_world)`

#### `Sage10kDoor._create_handle_in_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:L673-L715`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py#L673-L715) (43 LOC)

```python
def _create_handle_in_world(self, world: World, door: Door) -> Handle
```

**Explanation:** Creates a `Handle` body for a SAGE-10k `door`, testing whether the candidate handle position falls inside the room's `Floor` XY bounding box and flipping it to `max_point.x` with `yaw=pi` when `is_handle_in_room and self.opens_inward`, then attaches the handle as a part of `door`.

**Contract (Docstring):** Create the handle of the door.

**Parameters:**
- `world`: `World` — The world where the handle is created.
- `door`: `Door` — The door to create the handle for.

**Returns:** `Handle` — The handle of the door.

**Implementation Details:**
- Key calls: `world.modify_world`, `Handle.create_with_new_body_in_world`, `Scale`, `door.add`, `world.transform`, `HomogeneousTransformationMatrix.from_xyz_rpy`, `floor_bounding_box.event.marginal(variables=SpatialVariables.xy).contains`, `floor_bounding_box.event.marginal`, `floor.root.collision.as_bounding_box_collection_at_origin`, `world.get_semantic_annotations_by_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:669 (Sage10kDoor.create_in_world)`

#### `Sage10kDoor._create_hinge_in_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:L717-L740`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py#L717-L740) (24 LOC)

```python
def _create_hinge_in_world(self, door: Door) -> ActiveConnection1DOF
```

**Explanation:** Hang the door on the hinge that makes it openable.

**Parameters:**
- `door`: `Door` — The door to create the hinge for.

**Returns:** `ActiveConnection1DOF` — The revolute connection the door swings on.

**Implementation Details:**
- Key calls: `door.mount_on_movable_joint`, `ScrewAxisConnectionSpecification`, `ScrewAxisConnection.create_revolute_screw_axis`, `Vector3.Z`, `DegreeOfFreedomLimits.from_position_range_and_speed`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:670 (Sage10kDoor.create_in_world)`

### Class `Sage10kRoom`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:L744-L941`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py#L744-L941) | **Bases:** `Sage10kWithID` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

A room of the Sage10k dataset.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `room_type` | `str` | *(required)* | The type of the room. |
| `dimensions` | `Sage10kSize` | *(required)* | The scale of the room. |
| `position` | `Sage10kPosition` | *(required)* | The position of the rooms lower left corner?  in the scene. |
| `floor_material` | `str` | *(required)* | The floor materials filename found in the `materials` folder. |
| `objects` | `list[Sage10kObject]` | `field(default_factory=list)` | Objects found in this room. |
| `walls` | `list[Sage10kWall]` | `field(default_factory=list)` | Walls of this room. |
| `doors` | `list[Sage10kDoor]` | `field(default_factory=list)` | The doors of the room. |

#### `Sage10kRoom._create_floor`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:L786-L844`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py#L786-L844) (59 LOC)

```python
def _create_floor(self, world: World, directory: Path, parent: KinematicStructureEntity) -> Floor
```

**Explanation:** Builds a 1 cm thick textured `Floor` body centered at `(position.x + width/2, position.y + length/2, position.z)` with Z-axis UV projection from `directory / materials / <floor_material>.png` and returns the `Floor` semantic annotation.

**Contract (Docstring):** Create the floor of this room.

**Parameters:**
- `world`: `World` — The world to create the floor in.
- `directory`: `Path` — The directory of this scene
- `parent`: `KinematicStructureEntity` — The parent kinematic structure entity.

**Returns:** `Floor` — The annotation of the created floor.

**Implementation Details:**
- Key calls: `ShapeCollection`, `Mesh.from_trimesh`, `HomogeneousTransformationMatrix`, `str`, `world.modify_world`, `Floor.create_with_new_body_in_world`, `Scale`, `HomogeneousTransformationMatrix.from_xyz_rpy`, `Mesh.project_texture_coordinates`, `np.array` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:853 (Sage10kRoom.create_in_world)`

#### `Sage10kRoom.create_in_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:L846-L913`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py#L846-L913) (68 LOC)

```python
def create_in_world(self, world: World, directory: Path, parent: KinematicStructureEntity, **kwargs) -> Body
```

**Explanation:** Materializes an entire SAGE-10k room in `world`: creates the floor (`_create_floor`), builds every wall and its attached doors (re-projecting wall UVs after door cutouts modify the wall mesh), adds a `RoomWithWallsAndDoors` semantic annotation, and spawns all `self.objects`.

**Inherited Contract (`semantic_digital_twin.adapters.sage_10k_dataset.schema.Sage10kWithID.create_in_world`):** Create the object in the world by getting its geometry from the provided
information. Spawn bodies, regions, connections, and semantic annotations.

**Parameters:**
- `world`: `World` — The world to create the instances in.
- `directory`: `Path` — The directory where the `layout*.json` and all its referenced files are found.
- `parent`: `KinematicStructureEntity` — The parent of the newly created entities
- `**kwargs`

**Returns:** `Body` — The relevant created body

**Implementation Details:**
- Key calls: `sage_object.create_in_world`, `world.modify_world`, `world.add_semantic_annotation`, `RoomWithWallsAndDoors`, `wall.create_in_world`, `walls_of_room.append`, `door.create_in_world`, `Mesh.project_texture_coordinates`, `np.array`, `ShapeCollection` (+4 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.adapters.sage_10k_dataset.schema.Sage10kWithID.create_in_world`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:1018 (Sage10kScene.create_world)`

#### `Sage10kRoom.to_json`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:L915-L926`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py#L915-L926) (12 LOC)

```python
def to_json(self, **kwargs) -> dict[str, Any]
```

**Explanation:** Serializes this instance into a JSON-compatible dictionary representation.

**Parameters:**
- `**kwargs` — Keyword arguments to hand on to the `to_json` calls for the values this object holds.

**Returns:** `dict[str, Any]` — The JSON dict

**Implementation Details:**
- Recursive implementation.
- Key calls: `get_full_class_name`, `to_json`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.SubclassJSONSerializer.to_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer.to_json`

#### `Sage10kRoom._from_json`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:L929-L941`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py#L929-L941) (13 LOC)

```python
@classmethod
def _from_json(cls, *, data: dict[str, Any], **kwargs) -> Sage10kRoom
```

**Explanation (Inherited from `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`):** Create an instance from a json dict.

This method is called from the from_json method after the correct subclass is
determined and should be overwritten by the subclass.

Deserializes and reconstructs an instance from a JSON dictionary payload.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON dict
- `**kwargs` — Additional keyword arguments to pass to the constructor of the subclass.

**Returns:** `Sage10kRoom` — The deserialized object

**Implementation Details:**
- Key calls: `cls`, `Sage10kSize._from_json`, `Sage10kPosition._from_json`, `Sage10kObject._from_json`, `Sage10kWall._from_json`, `Sage10kDoor._from_json`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:1003 (Sage10kScene._from_json)`

### Class `Sage10kScene`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:L945-L1024`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py#L945-L1024) | **Bases:** `Sage10kWithID` | **Decorators:** `@dataclass` | **Class references:** 4 prod, 2 test

An entire scene from Sage10k.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `building_style` | `str` | *(required)* | A textual description of the building style. |
| `description` | `str` | *(required)* | A textual description of the scene. |
| `created_from_text` | `str` | *(required)* | I think this is the entire prompt that was used to generate the scene.  Usually contains just the descriptiom + 'Complete layout with doors/windows:' |
| `total_area` | `float` | *(required)* | The total area of the scene in square meters. |
| `rooms` | `list[Sage10kRoom]` | `field(default_factory=list)` | The rooms of the scene. |
| `directory` | `Path \| None` | `None` | The directory of the scenes json file.  The layout files are named like `layout*.json`. |

#### `Sage10kScene.to_json`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:L984-L993`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py#L984-L993) (10 LOC)

```python
def to_json(self, **kwargs) -> dict[str, Any]
```

**Explanation:** Serializes this instance into a JSON-compatible dictionary representation.

**Parameters:**
- `**kwargs` — Keyword arguments to hand on to the `to_json` calls for the values this object holds.

**Returns:** `dict[str, Any]` — The JSON dict

**Implementation Details:**
- Recursive implementation.
- Delegates partially to `super()`.
- Key calls: `super().to_json`, `super`, `to_json`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.SubclassJSONSerializer.to_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer.to_json`

#### `Sage10kScene._from_json`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:L996-L1004`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py#L996-L1004) (9 LOC)

```python
@classmethod
def _from_json(cls, *, data: dict[str, Any], **kwargs) -> Sage10kScene
```

**Explanation (Inherited from `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`):** Create an instance from a json dict.

This method is called from the from_json method after the correct subclass is
determined and should be overwritten by the subclass.

Deserializes and reconstructs an instance from a JSON dictionary payload.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON dict
- `**kwargs` — Additional keyword arguments to pass to the constructor of the subclass.

**Returns:** `Sage10kScene` — The deserialized object

**Implementation Details:**
- Key calls: `cls`, `Sage10kRoom._from_json`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/loader.py:100 (Sage10kDatasetLoader._parse_json)`

#### `Sage10kScene.create_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:L1006-L1024`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py#L1006-L1024) (19 LOC)

```python
def create_world(self) -> World
```

**Explanation:** Builds a semantically annotated `World` for an entire SAGE-10k scene by adding a root `map` `Body` inside `world.modify_world()` and calling `room.create_in_world(world, directory, parent=root)` for every room in `self.rooms`.

**Returns:** `World` — The semantically annotated world.

**Implementation Details:**
- Key calls: `room.create_in_world`, `world.modify_world`, `world.add_body`, `Body`, `PrefixedName`, `World`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 0, dynamic: 0, tests: 2)
- Cross-package callers: `experiments/src/experiments/graph_of_convex_sets_experiments.py:353 (GraphOfConvexSetsFreespaceBenchmark.for_sage10k_scene)`, `experiments/src/experiments/sage_10k/demos.py:79 (Sage10kAbstractDemoHSRB.create_world)`
- Test references: `test/semantic_digital_twin_test/test_sage_10k/test_loader.py:81 (test_loader)`, `test/semantic_digital_twin_test/test_sage_10k/test_loader.py:101 (test_different_decomposition_methods)`
