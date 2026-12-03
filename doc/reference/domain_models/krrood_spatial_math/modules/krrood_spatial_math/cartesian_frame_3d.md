[Master Index](../../../../README.md) / [Package Guide (`domain_models/krrood_spatial_math`)](../../README.md)

# Module `krrood_spatial_math.cartesian_frame_3d`

- **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/cartesian_frame_3d.py`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/cartesian_frame_3d.py) (98 lines)
- **Package / Subpackage:** `domain_models/krrood_spatial_math`
- **Definitions:** 4 classes, 0 top-level functions, 3 total functions/methods (2 active, 0 test-only, 1 unreferenced)

## Overview

Defines the dependency-free spatial frame abstraction layer shared across CRAM: `CartesianFrame3D` (a right-handed 3D frame in metres with `HasName`, `HasID`, and `express_in_own_frame`), `ValueInCartesianFrame3D`, `CartesianFrame3DResolver`, and `CartesianFrame3DReference`. Decouples spatial math from concrete kinematic worlds while enabling `semantic_digital_twin` (`KinematicStructureEntity` and `WorldEntityWithIDKwargsTracker`) to bind and resolve serialized frame UUID references during JSON deserialization.

## Contents

- **Classes:** [`CartesianFrame3D`](#class-cartesianframe3d) (1 methods), [`ValueInCartesianFrame3D`](#class-valueincartesianframe3d) (0 methods), [`CartesianFrame3DResolver`](#class-cartesianframe3dresolver) (1 methods), [`CartesianFrame3DReference`](#class-cartesianframe3dreference) (1 methods)

## Classes

### Class `CartesianFrame3D`

**Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/cartesian_frame_3d.py:L18-L31`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/cartesian_frame_3d.py#L18-L31) | **Bases:** `HasName[NameT]`, `HasID`, `Interface` | **Class references:** 50 prod, 7 test

A right-handed Cartesian frame in three dimensions, in metres, such as the frame of
a robot's body.

#### `CartesianFrame3D.express_in_own_frame`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/cartesian_frame_3d.py:L25-L31`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/cartesian_frame_3d.py#L25-L31) (7 LOC)

```python
@abstractmethod
def express_in_own_frame(self, value: ValueInCartesianFrame3DT) -> ValueInCartesianFrame3DT
```

**Explanation:** Abstract method on the `CartesianFrame3D` interface that transforms a `ValueInCartesianFrame3D` into coordinates expressed in `self`. Implemented by `semantic_digital_twin`'s `KinematicStructureEntity` (delegating to the owning `World` forward kinematics) and invoked by `OrthogonalProjection.project` and `Pose2D.from_pose` when re-expressing values onto a target frame.

**Parameters:**
- `value`: `ValueInCartesianFrame3DT` — A value in the same space as this frame.

**Returns:** `ValueInCartesianFrame3DT` — The same value, given in this frame.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within domain_models (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 1)
- Overridden by: `semantic_digital_twin.world_description.world_entity.KinematicStructureEntity.express_in_own_frame`
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:1576 (OrthogonalProjection.project)`
- Test references: `test/krrood_spatial_math_test/test_cartesian_frames.py:30 (test_a_three_dimensional_cartesian_frame_declares_expressing_values_in_it)`

### Class `ValueInCartesianFrame3D`

**Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/cartesian_frame_3d.py:L34-L42`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/cartesian_frame_3d.py#L34-L42) | **Bases:** `Interface` | **Class references:** 3 prod, 8 test

A value, such as a point or a pose, given in a `CartesianFrame3D`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `reference_frame` | `CartesianFrame3D \| None` | *(required)* | The frame the value is given in, or *None* where the value is given in no frame. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `CartesianFrame3DResolver`

**Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/cartesian_frame_3d.py:L53-L68`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/cartesian_frame_3d.py#L53-L68) | **Bases:** `Interface` | **Class references:** 3 prod, 2 test

Finds the Cartesian frames serialized spatial types refer to, while one JSON
document is deserialized.

It travels through nested `from_json` calls in their keyword arguments.

#### `CartesianFrame3DResolver.get`

- **Kind:** `abstractmethod` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/cartesian_frame_3d.py:L62-L68`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/cartesian_frame_3d.py#L62-L68) (7 LOC)

```python
@abstractmethod
def get(self, key: UUID, name: Any=None) -> CartesianFrame3D
```

**Explanation:** Abstract lookup method resolving a serialized frame `UUID` (`key`, with optional human-readable `name` for error reporting) back to a live `CartesianFrame3D` instance during JSON deserialization. Implemented by `WorldEntityWithIDKwargsTracker` in `semantic_digital_twin` and invoked through `CartesianFrame3DReference.resolve`.

**Parameters:**
- `key`: `UUID` — The identifier the document refers to the frame with.
- `name`: `Any` = `None` — The name the reference to the frame went by, which says which frame was meant when it cannot be found.

**Returns:** `CartesianFrame3D` — The frame with that identifier.

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `CartesianFrame3DReference`

**Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/cartesian_frame_3d.py:L75-L98`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/cartesian_frame_3d.py#L75-L98) | **Bases:** `ObjectReference` | **Decorators:** `@dataclass` | **Class references:** 4 prod, 3 test

How a serialized spatial type points at a `CartesianFrame3D`.

#### `CartesianFrame3DReference.resolve`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/cartesian_frame_3d.py:L80-L98`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/cartesian_frame_3d.py#L80-L98) (19 LOC)

```python
def resolve(self, *, data: dict[str, Any], **kwargs) -> CartesianFrame3D
```

**Explanation:** Resolves a serialized frame reference in JSON dictionary `data` by scanning `kwargs.values()` for a `CartesianFrame3DResolver` instance. Raises `MissingCartesianFrame3DResolver` if none is found; otherwise deserializes `data[self.id_key]` and optional `data.get(self.name_key)` via `from_json` and delegates lookup to `resolvers[0].get(...)`.

**Inherited Contract (`krrood.adapters.object_reference.ObjectReference.resolve`):** The object a serialized object refers to.

**Parameters:**
- `data`: `dict[str, Any]` — The serialized spatial type that refers to the frame.
- `**kwargs` — The keyword arguments of the `from_json` call, which carry the `CartesianFrame3DResolver` that finds the frame.

**Returns:** `CartesianFrame3D` — The frame the serialized spatial type refers to.

**Implementation Details:**
- Key calls: `resolvers[0].get`, `from_json`, `data.get`, `MissingCartesianFrame3DResolver`, `kwargs.values`, `isinstance`
- Raises: `MissingCartesianFrame3DResolver` (If the kwargs carry no `CartesianFrame3DResolver`.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within domain_models (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Overrides: `krrood.adapters.object_reference.ObjectReference.resolve`
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:194 (SpatialType._parse_optional_frame_from_json)`
- Test references: `test/krrood_spatial_math_test/test_cartesian_frames.py:44 (test_a_reference_resolves_to_the_readers_frame)`, `test/krrood_spatial_math_test/test_cartesian_frames.py:53 (test_a_reference_cannot_be_resolved_without_a_resolver)`
