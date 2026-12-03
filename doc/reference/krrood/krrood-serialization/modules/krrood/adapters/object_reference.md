[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-serialization`)](../../../README.md)

# Module `krrood.adapters.object_reference`

- **Source:** [`krrood/krrood-serialization/src/krrood/adapters/object_reference.py`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/object_reference.py) (63 lines)
- **Package / Subpackage:** `krrood/krrood-serialization`
- **Definitions:** 1 classes, 0 top-level functions, 4 total functions/methods (3 active, 0 test-only, 1 unreferenced)

## Overview

Defines the abstract `ObjectReference` dataclass for serializing non-owning references to `HasID` (and optionally `HasName`) objects without duplicating their payloads. Writes `<subject>_id` and optional diagnostic `<subject>_name` fields via `write()`, while subclasses implement `resolve()` to recover the referenced object during deserialization.

## Contents

- **Classes:** [`ObjectReference`](#class-objectreference) (4 methods)

## Classes

### Class `ObjectReference`

**Source:** [`krrood/krrood-serialization/src/krrood/adapters/object_reference.py:L15-L63`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/object_reference.py#L15-L63) | **Bases:** `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 2 test

How a serialized object points at an object it does not contain: by the object's
`krrood.patterns.identifier_and_name.HasID` identifier and, where it has
one, its `krrood.patterns.identifier_and_name.HasName` name, which says
which object was meant where it cannot be found.

The name is never looked up with, so two objects sharing one name stay apart.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `subject` | `str` | *(required)* | What the referring object calls the object it refers to, for example `parent`. |

#### `ObjectReference.id_key`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/object_reference.py:L31-L35`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/object_reference.py#L31-L35) (5 LOC)

```python
@property
def id_key(self) -> str
```

**Explanation:** Property computing the JSON dictionary key `f"{self.subject}_id"` where the referenced object's identifier is stored. Used by both `write()` and domain-specific `resolve()` implementations (such as `CartesianFrame3DReference` and `SpatialType` in `krrood_spatial_math`).

**Contract (Docstring):** Where the identifier of the object sits in the serialized object.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (4 sites) (cross-pkg: 4, intra-pkg: 1, dynamic: 1, tests: 1)
- Cross-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/cartesian_frame_3d.py:95 (CartesianFrame3DReference.resolve)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/cartesian_frame_3d.py:97 (CartesianFrame3DReference.resolve)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:192 (SpatialType._parse_optional_frame_from_json)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/world_entity_kwargs_tracker.py:35 (WorldEntityReference.resolve)`
- Intra-package callers: `krrood/krrood-serialization/src/krrood/adapters/object_reference.py:51 (ObjectReference.write)`
- Test references: `test/krrood_test/dataset/identified_objects.py:60 (LandmarkReference.resolve)`

#### `ObjectReference.name_key`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/object_reference.py:L38-L42`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/object_reference.py#L38-L42) (5 LOC)

```python
@property
def name_key(self) -> str
```

**Explanation:** Property computing the JSON dictionary key `f"{self.subject}_name"` used to store the optional diagnostic name of a `HasName` referenced object for clearer `UntrackedObjectError` reporting.

**Contract (Docstring):** Where the name of the object sits in the serialized object, if it has one.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 1, dynamic: 0, tests: 0)
- Cross-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/cartesian_frame_3d.py:97 (CartesianFrame3DReference.resolve)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/world_entity_kwargs_tracker.py:35 (WorldEntityReference.resolve)`
- Intra-package callers: `krrood/krrood-serialization/src/krrood/adapters/object_reference.py:54 (ObjectReference.write)`

#### `ObjectReference.write`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/object_reference.py:L44-L54`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/object_reference.py#L44-L54) (11 LOC)

```python
def write(self, *, data: dict[str, Any], identified_object: HasID) -> None
```

**Explanation:** Writes a non-owning reference to `identified_object` into the serialized JSON dictionary `data` by encoding `identified_object.id` under `self.id_key` via `to_json`, and—if `identified_object` also implements `HasName`—storing `to_json(identified_object.name)` under `self.name_key`. Used across `krrood_spatial_math` and `semantic_digital_twin` when serializing frame and degree-of-freedom references.

**Contract (Docstring):** Put the reference to an object into a serialized object.

**Parameters:**
- `data`: `dict[str, Any]` — The json of the object that refers to it.
- `identified_object`: `HasID` — The object it refers to.

**Returns:** `None`

**Implementation Details:**
- Key calls: `to_json`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (4 sites) (cross-pkg: 4, intra-pkg: 0, dynamic: 0, tests: 2)
- Cross-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:135 (SpatialType._frames_to_json)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:356 (HomogeneousTransformationMatrix._frames_to_json)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/degree_of_freedom.py:67 (DegreeOfFreedomVariable._value_to_json)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:1097 (Connection.to_json)`
- Test references: `test/krrood_spatial_math_test/test_cartesian_frames.py:40 (test_a_reference_resolves_to_the_readers_frame)`, `test/krrood_spatial_math_test/test_cartesian_frames.py:50 (test_a_reference_cannot_be_resolved_without_a_resolver)`

#### `ObjectReference.resolve`

- **Kind:** `abstractmethod` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/object_reference.py:L57-L63`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/object_reference.py#L57-L63) (7 LOC)

```python
@abstractmethod
def resolve(self, *, data: dict[str, Any], **kwargs) -> HasID
```

**Explanation:** The object a serialized object refers to.

**Parameters:**
- `data`: `dict[str, Any]` — The json of the object that refers to it.
- `**kwargs` — The kwargs of the `_from_json` that is reading it.

**Returns:** `HasID`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overridden by: `krrood_spatial_math.cartesian_frame_3d.CartesianFrame3DReference.resolve`, `semantic_digital_twin.adapters.world_entity_kwargs_tracker.WorldEntityReference.resolve`
