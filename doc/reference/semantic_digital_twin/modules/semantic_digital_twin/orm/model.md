[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.orm.model`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/orm/model.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/orm/model.py) (516 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 15 classes, 0 top-level functions, 40 total functions/methods (37 active, 0 test-only, 3 unreferenced)

## Overview

Provides custom ORMatic alternative mappings (such as `PoseMapping`, `Point3Mapping`, `QuaternionMapping`, and world/entity mappings) and SQLAlchemy column types (including `TrimeshType` using binary STL serialization) for persisting `semantic_digital_twin` domain objects in relational databases.

> **Module docstring:** The alternative mappings and column types semantic_digital_twin stores its
non-dataclass types, such as the world and the spatial types, with.

## Contents

- **Classes:** [`WorldMapping`](#class-worldmapping) (3 methods), [`WorldStateMapping`](#class-worldstatemapping) (2 methods), [`Vector3Mapping`](#class-vector3mapping) (2 methods), [`Point3Mapping`](#class-point3mapping) (2 methods), [`QuaternionMapping`](#class-quaternionmapping) (2 methods), [`AxisAngleMapping`](#class-axisanglemapping) (3 methods), [`DisplacementMapping`](#class-displacementmapping) (3 methods), [`TwistMapping`](#class-twistmapping) (3 methods), [`ScrewAxisMapping`](#class-screwaxismapping) (3 methods), [`RotationMatrixMapping`](#class-rotationmatrixmapping) (3 methods), [`HomogeneousTransformationMatrixMapping`](#class-homogeneoustransformationmatrixmapping) (3 methods), [`PoseMapping`](#class-posemapping) (4 methods), [`Point2Mapping`](#class-point2mapping) (2 methods), [`Pose2DMapping`](#class-pose2dmapping) (3 methods), [`TrimeshType`](#class-trimeshtype) (2 methods)

## Classes

### Class `WorldMapping`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/orm/model.py:L52-L94`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/orm/model.py#L52-L94) | **Bases:** `HasSimulatorProperties`, `AlternativeMapping[World]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 2 test

A world as ORMatic stores it: the modifications that build it again, its state and
its entities.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `kinematic_structure_entities` | `list[KinematicStructureEntity]` | *(required)* |  |
| `connections` | `list[Connection]` | *(required)* |  |
| `semantic_annotations` | `list[SemanticAnnotation]` | *(required)* |  |
| `degrees_of_freedom` | `list[DegreeOfFreedom]` | *(required)* |  |
| `state` | `WorldState` | *(required)* |  |
| `name` | `str \| None` | *(required)* |  |
| `modification_history` | `list[WorldModelModificationBlock]` | *(required)* |  |

#### `WorldMapping.from_domain_object`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/orm/model.py:L67-L77`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/orm/model.py#L67-L77) (11 LOC)

```python
@classmethod
def from_domain_object(cls, *, obj: World)
```

**Explanation (Inherited from `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.from_domain_object`):** Create this from a domain object.

Do not create any DAOs here but the target DAO of `T`. The rest of the `to_dao`
algorithm will process the fields of the created instance.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `obj`: `World` — The source object.

**Returns:** A new instance of this mapping class.

**Implementation Details:**
- Key calls: `cls`, `list`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.from_domain_object) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.from_domain_object`
- Test references: `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:118 (test_rotation_survives_being_stored_as_axis_angle)`, `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:151 (test_a_vector_pair_survives_being_stored)`

#### `WorldMapping.to_domain_object`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/orm/model.py:L79-L88`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/orm/model.py#L79-L88) (10 LOC)

```python
def to_domain_object(self) -> World
```

**Explanation (Inherited from `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.to_domain_object`):** Create a domain object from this instance.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `World` — The constructed domain object.

**Implementation Details:**
- Key calls: `result.modify_world`, `modification_block.apply`, `World`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.to_domain_object) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.to_domain_object`
- Test references: `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:119 (test_rotation_survives_being_stored_as_axis_angle)`, `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:151 (test_a_vector_pair_survives_being_stored)`

#### `WorldMapping.required_pre_build_classes`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/orm/model.py:L91-L92`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/orm/model.py#L91-L92) (2 LOC)

```python
@classmethod
def required_pre_build_classes(cls) -> list[type]
```

**Explanation (Inherited from `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.required_pre_build_classes`):** A list of other classes that have to be built before this one in the `from_dao`
algorithm.

The types inside the list are the domain types, not the data access objects nor
the alternative mappings.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `list[type]` — Returns `[WorldState, SpatialType, WorldEntity]`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.required_pre_build_classes) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.required_pre_build_classes`

### Class `WorldStateMapping`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/orm/model.py:L98-L114`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/orm/model.py#L98-L114) | **Bases:** `AlternativeMapping[WorldState]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 2 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `data` | `list[float]` | *(required)* |  |
| `ids` | `list[UUID]` | *(required)* |  |

#### `WorldStateMapping.from_domain_object`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/orm/model.py:L103-L107`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/orm/model.py#L103-L107) (5 LOC)

```python
@classmethod
def from_domain_object(cls, *, obj: WorldState)
```

**Explanation (Inherited from `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.from_domain_object`):** Create this from a domain object.

Do not create any DAOs here but the target DAO of `T`. The rest of the `to_dao`
algorithm will process the fields of the created instance.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `obj`: `WorldState` — The source object.

**Returns:** A new instance of this mapping class.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.from_domain_object) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.from_domain_object`
- Test references: `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:118 (test_rotation_survives_being_stored_as_axis_angle)`, `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:151 (test_a_vector_pair_survives_being_stored)`

#### `WorldStateMapping.to_domain_object`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/orm/model.py:L109-L114`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/orm/model.py#L109-L114) (6 LOC)

```python
def to_domain_object(self) -> WorldState
```

**Explanation (Inherited from `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.to_domain_object`):** Create a domain object from this instance.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `WorldState` — The constructed domain object.

**Implementation Details:**
- Key calls: `WorldState`, `np.array(self.data, dtype=np.float64).reshape`, `np.array`, `len`, `enumerate`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.to_domain_object) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.to_domain_object`
- Test references: `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:119 (test_rotation_survives_being_stored_as_axis_angle)`, `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:151 (test_a_vector_pair_survives_being_stored)`

### Class `Vector3Mapping`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/orm/model.py:L118-L139`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/orm/model.py#L118-L139) | **Bases:** `AlternativeMapping[Vector3]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 2 test

The coordinates of a `Vector3`, as they evaluate in the world's state when
it is stored, and the frame it is expressed in.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `x` | `float` | *(required)* |  |
| `y` | `float` | *(required)* |  |
| `z` | `float` | *(required)* |  |
| `reference_frame` | `KinematicStructureEntity \| None` | *(required)* |  |

#### `Vector3Mapping.from_domain_object`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/orm/model.py:L131-L134`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/orm/model.py#L131-L134) (4 LOC)

```python
@classmethod
def from_domain_object(cls, *, obj: Vector3)
```

**Explanation (Inherited from `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.from_domain_object`):** Create this from a domain object.

Do not create any DAOs here but the target DAO of `T`. The rest of the `to_dao`
algorithm will process the fields of the created instance.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `obj`: `Vector3` — The source object.

**Returns:** A new instance of this mapping class.

**Implementation Details:**
- Key calls: `cls`, `obj.evaluate().tolist`, `obj.evaluate`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.from_domain_object) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.from_domain_object`
- Test references: `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:118 (test_rotation_survives_being_stored_as_axis_angle)`, `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:151 (test_a_vector_pair_survives_being_stored)`

#### `Vector3Mapping.to_domain_object`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/orm/model.py:L136-L139`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/orm/model.py#L136-L139) (4 LOC)

```python
def to_domain_object(self) -> Vector3
```

**Explanation (Inherited from `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.to_domain_object`):** Create a domain object from this instance.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `Vector3` — The constructed domain object.

**Implementation Details:**
- Key calls: `Vector3`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.to_domain_object) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.to_domain_object`
- Test references: `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:119 (test_rotation_survives_being_stored_as_axis_angle)`, `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:151 (test_a_vector_pair_survives_being_stored)`

### Class `Point3Mapping`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/orm/model.py:L143-L164`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/orm/model.py#L143-L164) | **Bases:** `AlternativeMapping[Point3]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 2 test

The coordinates of a `Point3`, as they evaluate in the world's state when it
is stored, and the frame it is expressed in.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `x` | `float` | *(required)* |  |
| `y` | `float` | *(required)* |  |
| `z` | `float` | *(required)* |  |
| `reference_frame` | `KinematicStructureEntity \| None` | *(required)* |  |

#### `Point3Mapping.from_domain_object`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/orm/model.py:L156-L159`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/orm/model.py#L156-L159) (4 LOC)

```python
@classmethod
def from_domain_object(cls, *, obj: Point3)
```

**Explanation (Inherited from `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.from_domain_object`):** Create this from a domain object.

Do not create any DAOs here but the target DAO of `T`. The rest of the `to_dao`
algorithm will process the fields of the created instance.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `obj`: `Point3` — The source object.

**Returns:** A new instance of this mapping class.

**Implementation Details:**
- Key calls: `cls`, `obj.evaluate().tolist`, `obj.evaluate`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.from_domain_object) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.from_domain_object`
- Test references: `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:118 (test_rotation_survives_being_stored_as_axis_angle)`, `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:151 (test_a_vector_pair_survives_being_stored)`

#### `Point3Mapping.to_domain_object`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/orm/model.py:L161-L164`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/orm/model.py#L161-L164) (4 LOC)

```python
def to_domain_object(self) -> Point3
```

**Explanation (Inherited from `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.to_domain_object`):** Create a domain object from this instance.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `Point3` — The constructed domain object.

**Implementation Details:**
- Key calls: `Point3`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Overrides: `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.to_domain_object`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/orm/model.py:438 (PoseMapping.from_point_mapping_quaternion_mapping)`
- Test references: `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:119 (test_rotation_survives_being_stored_as_axis_angle)`, `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:151 (test_a_vector_pair_survives_being_stored)`

### Class `QuaternionMapping`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/orm/model.py:L168-L194`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/orm/model.py#L168-L194) | **Bases:** `AlternativeMapping[Quaternion]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 2 test

The components of a `Quaternion`, as they evaluate in the world's state when
it is stored, and the frame it is expressed in.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `x` | `float` | *(required)* |  |
| `y` | `float` | *(required)* |  |
| `z` | `float` | *(required)* |  |
| `w` | `float` | *(required)* |  |
| `reference_frame` | `KinematicStructureEntity \| None` | *(required)* |  |

#### `QuaternionMapping.from_domain_object`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/orm/model.py:L182-L185`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/orm/model.py#L182-L185) (4 LOC)

```python
@classmethod
def from_domain_object(cls, *, obj: Quaternion)
```

**Explanation (Inherited from `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.from_domain_object`):** Create this from a domain object.

Do not create any DAOs here but the target DAO of `T`. The rest of the `to_dao`
algorithm will process the fields of the created instance.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `obj`: `Quaternion` — The source object.

**Returns:** A new instance of this mapping class.

**Implementation Details:**
- Key calls: `cls`, `obj.evaluate().tolist`, `obj.evaluate`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.from_domain_object) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.from_domain_object`
- Test references: `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:118 (test_rotation_survives_being_stored_as_axis_angle)`, `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:151 (test_a_vector_pair_survives_being_stored)`

#### `QuaternionMapping.to_domain_object`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/orm/model.py:L187-L194`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/orm/model.py#L187-L194) (8 LOC)

```python
def to_domain_object(self) -> Quaternion
```

**Explanation (Inherited from `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.to_domain_object`):** Create a domain object from this instance.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `Quaternion` — The constructed domain object.

**Implementation Details:**
- Key calls: `Quaternion`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Overrides: `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.to_domain_object`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/orm/model.py:439 (PoseMapping.from_point_mapping_quaternion_mapping)`
- Test references: `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:119 (test_rotation_survives_being_stored_as_axis_angle)`, `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:151 (test_a_vector_pair_survives_being_stored)`

### Class `AxisAngleMapping`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/orm/model.py:L198-L223`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/orm/model.py#L198-L223) | **Bases:** `AlternativeMapping[AxisAngle]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 2 test

The axis of an `AxisAngle` and its angle, as the angle evaluates in the
world's state when it is stored, and the frame it is expressed in.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `axis` | `Vector3` | *(required)* |  |
| `angle` | `float` | *(required)* |  |
| `reference_frame` | `KinematicStructureEntity \| None` | *(required)* |  |

#### `AxisAngleMapping.from_domain_object`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/orm/model.py:L209-L214`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/orm/model.py#L209-L214) (6 LOC)

```python
@classmethod
def from_domain_object(cls, *, obj: AxisAngle)
```

**Explanation (Inherited from `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.from_domain_object`):** Create this from a domain object.

Do not create any DAOs here but the target DAO of `T`. The rest of the `to_dao`
algorithm will process the fields of the created instance.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `obj`: `AxisAngle` — The source object.

**Returns:** A new instance of this mapping class.

**Implementation Details:**
- Key calls: `cls`, `float`, `obj.angle.evaluate`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.from_domain_object) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.from_domain_object`
- Test references: `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:118 (test_rotation_survives_being_stored_as_axis_angle)`, `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:151 (test_a_vector_pair_survives_being_stored)`

#### `AxisAngleMapping.to_domain_object`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/orm/model.py:L216-L219`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/orm/model.py#L216-L219) (4 LOC)

```python
def to_domain_object(self) -> AxisAngle
```

**Explanation (Inherited from `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.to_domain_object`):** Create a domain object from this instance.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `AxisAngle` — The constructed domain object.

**Implementation Details:**
- Key calls: `AxisAngle`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.to_domain_object) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.to_domain_object`
- Test references: `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:119 (test_rotation_survives_being_stored_as_axis_angle)`, `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:151 (test_a_vector_pair_survives_being_stored)`

#### `AxisAngleMapping.required_pre_build_classes`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/orm/model.py:L222-L223`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/orm/model.py#L222-L223) (2 LOC)

```python
@classmethod
def required_pre_build_classes(cls) -> list[type]
```

**Explanation (Inherited from `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.required_pre_build_classes`):** A list of other classes that have to be built before this one in the `from_dao`
algorithm.

The types inside the list are the domain types, not the data access objects nor
the alternative mappings.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `list[type]` — Returns `[Vector3]`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.required_pre_build_classes) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.required_pre_build_classes`

### Class `DisplacementMapping`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/orm/model.py:L227-L249`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/orm/model.py#L227-L249) | **Bases:** `AlternativeMapping[Displacement]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 3 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `translation` | `Vector3` | *(required)* |  |
| `rotation_vector` | `Vector3` | *(required)* |  |
| `reference_frame` | `KinematicStructureEntity \| None` | *(required)* |  |

#### `DisplacementMapping.from_domain_object`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/orm/model.py:L233-L238`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/orm/model.py#L233-L238) (6 LOC)

```python
@classmethod
def from_domain_object(cls, *, obj: Displacement)
```

**Explanation (Inherited from `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.from_domain_object`):** Create this from a domain object.

Do not create any DAOs here but the target DAO of `T`. The rest of the `to_dao`
algorithm will process the fields of the created instance.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `obj`: `Displacement` — The source object.

**Returns:** A new instance of this mapping class.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.from_domain_object) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.from_domain_object`
- Test references: `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:118 (test_rotation_survives_being_stored_as_axis_angle)`, `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:151 (test_a_vector_pair_survives_being_stored)`

#### `DisplacementMapping.to_domain_object`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/orm/model.py:L240-L245`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/orm/model.py#L240-L245) (6 LOC)

```python
def to_domain_object(self) -> Displacement
```

**Explanation (Inherited from `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.to_domain_object`):** Create a domain object from this instance.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `Displacement` — The constructed domain object.

**Implementation Details:**
- Key calls: `Displacement`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.to_domain_object) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.to_domain_object`
- Test references: `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:119 (test_rotation_survives_being_stored_as_axis_angle)`, `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:151 (test_a_vector_pair_survives_being_stored)`

#### `DisplacementMapping.required_pre_build_classes`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/orm/model.py:L248-L249`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/orm/model.py#L248-L249) (2 LOC)

```python
@classmethod
def required_pre_build_classes(cls) -> list[type]
```

**Explanation (Inherited from `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.required_pre_build_classes`):** A list of other classes that have to be built before this one in the `from_dao`
algorithm.

The types inside the list are the domain types, not the data access objects nor
the alternative mappings.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `list[type]` — Returns `[Vector3]`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.required_pre_build_classes) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.required_pre_build_classes`

### Class `TwistMapping`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/orm/model.py:L253-L294`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/orm/model.py#L253-L294) | **Bases:** `AlternativeMapping[Twist]` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 0 prod, 3 test

A `Twist` stored as its two velocities and its reference frame.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `angular_velocity` | `Vector3` | *(required)* | The axis the body turns around, scaled by how fast it turns. |
| `linear_velocity` | `Vector3` | *(required)* | How fast the point of the body at the origin of the reference frame moves. |
| `reference_frame` | `KinematicStructureEntity \| None` | *(required)* | The frame along whose axes both velocities are given. |

#### `TwistMapping.from_domain_object`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/orm/model.py:L274-L279`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/orm/model.py#L274-L279) (6 LOC)

```python
@classmethod
def from_domain_object(cls, *, obj: Twist) -> Self
```

**Explanation (Inherited from `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.from_domain_object`):** Create this from a domain object.

Do not create any DAOs here but the target DAO of `T`. The rest of the `to_dao`
algorithm will process the fields of the created instance.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `obj`: `Twist` — The source object.

**Returns:** `Self` — A new instance of this mapping class.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.from_domain_object) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.from_domain_object`
- Test references: `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:118 (test_rotation_survives_being_stored_as_axis_angle)`, `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:151 (test_a_vector_pair_survives_being_stored)`

#### `TwistMapping.to_domain_object`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/orm/model.py:L281-L286`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/orm/model.py#L281-L286) (6 LOC)

```python
def to_domain_object(self) -> Twist
```

**Explanation (Inherited from `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.to_domain_object`):** Create a domain object from this instance.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `Twist` — The constructed domain object.

**Implementation Details:**
- Key calls: `Twist`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.to_domain_object) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.to_domain_object`
- Test references: `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:119 (test_rotation_survives_being_stored_as_axis_angle)`, `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:151 (test_a_vector_pair_survives_being_stored)`

#### `TwistMapping.required_pre_build_classes`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/orm/model.py:L289-L294`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/orm/model.py#L289-L294) (6 LOC)

```python
@classmethod
def required_pre_build_classes(cls) -> list[type]
```

**Explanation:** Extends `AlternativeMapping.required_pre_build_classes` by the
`Vector3` both vectors are stored as.

**Returns:** `list[type]` — Returns `[Vector3]`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.required_pre_build_classes) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.required_pre_build_classes`

### Class `ScrewAxisMapping`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/orm/model.py:L298-L341`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/orm/model.py#L298-L341) | **Bases:** `AlternativeMapping[ScrewAxis]` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 0 prod, 3 test

A `ScrewAxis` stored as its rotation and translation per unit of position and
its reference frame.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `rotation_per_unit_position` | `Vector3` | *(required)* | The axis the body turns around, scaled by the angle it turns by per unit of position. |
| `translation_per_unit_position` | `Vector3` | *(required)* | How far the point of the body at the origin of the reference frame moves per unit of position. |
| `reference_frame` | `KinematicStructureEntity \| None` | *(required)* | The frame along whose axes both parts are given. |

#### `ScrewAxisMapping.from_domain_object`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/orm/model.py:L321-L326`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/orm/model.py#L321-L326) (6 LOC)

```python
@classmethod
def from_domain_object(cls, *, obj: ScrewAxis) -> Self
```

**Explanation (Inherited from `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.from_domain_object`):** Create this from a domain object.

Do not create any DAOs here but the target DAO of `T`. The rest of the `to_dao`
algorithm will process the fields of the created instance.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `obj`: `ScrewAxis` — The source object.

**Returns:** `Self` — A new instance of this mapping class.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.from_domain_object) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.from_domain_object`
- Test references: `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:118 (test_rotation_survives_being_stored_as_axis_angle)`, `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:151 (test_a_vector_pair_survives_being_stored)`

#### `ScrewAxisMapping.to_domain_object`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/orm/model.py:L328-L333`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/orm/model.py#L328-L333) (6 LOC)

```python
def to_domain_object(self) -> ScrewAxis
```

**Explanation (Inherited from `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.to_domain_object`):** Create a domain object from this instance.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `ScrewAxis` — The constructed domain object.

**Implementation Details:**
- Key calls: `ScrewAxis`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.to_domain_object) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.to_domain_object`
- Test references: `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:119 (test_rotation_survives_being_stored_as_axis_angle)`, `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:151 (test_a_vector_pair_survives_being_stored)`

#### `ScrewAxisMapping.required_pre_build_classes`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/orm/model.py:L336-L341`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/orm/model.py#L336-L341) (6 LOC)

```python
@classmethod
def required_pre_build_classes(cls) -> list[type]
```

**Explanation:** Extends `AlternativeMapping.required_pre_build_classes` by the
`Vector3` both vectors are stored as.

**Returns:** `list[type]` — Returns `[Vector3]`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.required_pre_build_classes) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.required_pre_build_classes`

### Class `RotationMatrixMapping`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/orm/model.py:L345-L360`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/orm/model.py#L345-L360) | **Bases:** `AlternativeMapping[RotationMatrix]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 3 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `axis_angle` | `AxisAngle` | *(required)* |  |
| `reference_frame` | `KinematicStructureEntity \| None` | *(required)* |  |

#### `RotationMatrixMapping.from_domain_object`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/orm/model.py:L350-L351`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/orm/model.py#L350-L351) (2 LOC)

```python
@classmethod
def from_domain_object(cls, *, obj: RotationMatrix)
```

**Explanation (Inherited from `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.from_domain_object`):** Create this from a domain object.

Do not create any DAOs here but the target DAO of `T`. The rest of the `to_dao`
algorithm will process the fields of the created instance.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `obj`: `RotationMatrix` — The source object.

**Returns:** A new instance of this mapping class.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.from_domain_object) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.from_domain_object`
- Test references: `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:118 (test_rotation_survives_being_stored_as_axis_angle)`, `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:151 (test_a_vector_pair_survives_being_stored)`

#### `RotationMatrixMapping.to_domain_object`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/orm/model.py:L353-L356`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/orm/model.py#L353-L356) (4 LOC)

```python
def to_domain_object(self) -> RotationMatrix
```

**Explanation (Inherited from `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.to_domain_object`):** Create a domain object from this instance.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `RotationMatrix` — The constructed domain object.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.to_domain_object) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.to_domain_object`
- Test references: `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:119 (test_rotation_survives_being_stored_as_axis_angle)`, `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:151 (test_a_vector_pair_survives_being_stored)`

#### `RotationMatrixMapping.required_pre_build_classes`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/orm/model.py:L359-L360`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/orm/model.py#L359-L360) (2 LOC)

```python
@classmethod
def required_pre_build_classes(cls) -> list[type]
```

**Explanation (Inherited from `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.required_pre_build_classes`):** A list of other classes that have to be built before this one in the `from_dao`
algorithm.

The types inside the list are the domain types, not the data access objects nor
the alternative mappings.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `list[type]` — Returns `[AxisAngle]`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.required_pre_build_classes) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.required_pre_build_classes`

### Class `HomogeneousTransformationMatrixMapping`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/orm/model.py:L364-L392`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/orm/model.py#L364-L392) | **Bases:** `AlternativeMapping[HomogeneousTransformationMatrix]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 3 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `position` | `Point3` | *(required)* |  |
| `axis_angle` | `AxisAngle` | *(required)* |  |
| `reference_frame` | `KinematicStructureEntity \| None` | *(required)* |  |
| `child_frame` | `KinematicStructureEntity \| None` | *(required)* |  |

#### `HomogeneousTransformationMatrixMapping.from_domain_object`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/orm/model.py:L374-L380`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/orm/model.py#L374-L380) (7 LOC)

```python
@classmethod
def from_domain_object(cls, *, obj: HomogeneousTransformationMatrix)
```

**Explanation (Inherited from `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.from_domain_object`):** Create this from a domain object.

Do not create any DAOs here but the target DAO of `T`. The rest of the `to_dao`
algorithm will process the fields of the created instance.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `obj`: `HomogeneousTransformationMatrix` — The source object.

**Returns:** A new instance of this mapping class.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.from_domain_object) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.from_domain_object`
- Test references: `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:118 (test_rotation_survives_being_stored_as_axis_angle)`, `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:151 (test_a_vector_pair_survives_being_stored)`

#### `HomogeneousTransformationMatrixMapping.to_domain_object`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/orm/model.py:L382-L388`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/orm/model.py#L382-L388) (7 LOC)

```python
def to_domain_object(self) -> HomogeneousTransformationMatrix
```

**Explanation (Inherited from `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.to_domain_object`):** Create a domain object from this instance.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `HomogeneousTransformationMatrix` — The constructed domain object.

**Implementation Details:**
- Key calls: `HomogeneousTransformationMatrix.from_point_rotation_matrix`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.to_domain_object) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.to_domain_object`
- Test references: `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:119 (test_rotation_survives_being_stored_as_axis_angle)`, `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:151 (test_a_vector_pair_survives_being_stored)`

#### `HomogeneousTransformationMatrixMapping.required_pre_build_classes`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/orm/model.py:L391-L392`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/orm/model.py#L391-L392) (2 LOC)

```python
@classmethod
def required_pre_build_classes(cls) -> list[type]
```

**Explanation (Inherited from `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.required_pre_build_classes`):** A list of other classes that have to be built before this one in the `from_dao`
algorithm.

The types inside the list are the domain types, not the data access objects nor
the alternative mappings.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `list[type]` — Returns `[Point3, AxisAngle]`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.required_pre_build_classes) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.required_pre_build_classes`

### Class `PoseMapping`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/orm/model.py:L396-L445`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/orm/model.py#L396-L445) | **Bases:** `AlternativeMapping[Pose]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 3 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `position` | `Point3` | *(required)* |  |
| `axis_angle` | `AxisAngle` | *(required)* |  |
| `reference_frame` | `KinematicStructureEntity \| None` | `field(default=None, kw_only=True)` |  |

#### `PoseMapping.from_domain_object`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/orm/model.py:L402-L405`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/orm/model.py#L402-L405) (4 LOC)

```python
@classmethod
def from_domain_object(cls, *, obj: Pose)
```

**Explanation (Inherited from `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.from_domain_object`):** Create this from a domain object.

Do not create any DAOs here but the target DAO of `T`. The rest of the `to_dao`
algorithm will process the fields of the created instance.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `obj`: `Pose` — The source object.

**Returns:** A new instance of this mapping class.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.from_domain_object) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.from_domain_object`
- Test references: `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:118 (test_rotation_survives_being_stored_as_axis_angle)`, `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:151 (test_a_vector_pair_survives_being_stored)`

#### `PoseMapping.to_domain_object`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/orm/model.py:L407-L412`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/orm/model.py#L407-L412) (6 LOC)

```python
def to_domain_object(self) -> Pose
```

**Explanation (Inherited from `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.to_domain_object`):** Create a domain object from this instance.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `Pose` — The constructed domain object.

**Implementation Details:**
- Key calls: `Pose`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.to_domain_object) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.to_domain_object`
- Test references: `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:119 (test_rotation_survives_being_stored_as_axis_angle)`, `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:151 (test_a_vector_pair_survives_being_stored)`

#### `PoseMapping.from_point_mapping_quaternion_mapping`

- **Kind:** `classmethod` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/orm/model.py:L415-L441`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/orm/model.py#L415-L441) (27 LOC)

```python
@classmethod
def from_point_mapping_quaternion_mapping(cls, position: Point3Mapping, orientation: QuaternionMapping, reference_frame: KinematicStructureEntity) -> Pose
```

**Explanation:** Classmethod helper that reconstructs a domain `Pose` from a `Point3Mapping`, a `QuaternionMapping`, and a `reference_frame` by calling `.to_domain_object()` on both mappings. Currently unreferenced.

**Contract (Docstring):** Creates a Pose instance from a Point3Mapping and a QuaternionMapping.

This method constructs a Pose object by utilizing the provided Point3Mapping for
the position and the QuaternionMapping for the orientation. The resulting Pose
is associated with the specified reference frame.

**Parameters:**
- `position`: `Point3Mapping` — A Point3Mapping object that provides the position data for the Pose.
- `orientation`: `QuaternionMapping` — A QuaternionMapping object that provides the orientation data for the Pose.
- `reference_frame`: `KinematicStructureEntity` — The reference frame to which the Pose will be associated.

**Returns:** `Pose` — A Pose instance created from the given Point3Mapping and QuaternionMapping.

**Implementation Details:**
- Key calls: `Pose`, `position.to_domain_object`, `orientation.to_domain_object`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `PoseMapping.required_pre_build_classes`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/orm/model.py:L444-L445`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/orm/model.py#L444-L445) (2 LOC)

```python
@classmethod
def required_pre_build_classes(cls) -> list[type]
```

**Explanation (Inherited from `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.required_pre_build_classes`):** A list of other classes that have to be built before this one in the `from_dao`
algorithm.

The types inside the list are the domain types, not the data access objects nor
the alternative mappings.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `list[type]` — Returns `[Point3, AxisAngle]`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.required_pre_build_classes) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.required_pre_build_classes`

### Class `Point2Mapping`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/orm/model.py:L449-L467`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/orm/model.py#L449-L467) | **Bases:** `AlternativeMapping[Point2]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 2 test

The coordinates of a `Point2`, as they evaluate in the world's state when it
is stored, and the frame it is expressed in.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `x` | `float` | *(required)* |  |
| `y` | `float` | *(required)* |  |
| `reference_frame` | `KinematicStructureEntity \| None` | *(required)* |  |

#### `Point2Mapping.from_domain_object`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/orm/model.py:L461-L464`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/orm/model.py#L461-L464) (4 LOC)

```python
@classmethod
def from_domain_object(cls, *, obj: Point2)
```

**Explanation (Inherited from `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.from_domain_object`):** Create this from a domain object.

Do not create any DAOs here but the target DAO of `T`. The rest of the `to_dao`
algorithm will process the fields of the created instance.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `obj`: `Point2` — The source object.

**Returns:** A new instance of this mapping class.

**Implementation Details:**
- Key calls: `cls`, `obj.evaluate().tolist`, `obj.evaluate`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.from_domain_object) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.from_domain_object`
- Test references: `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:118 (test_rotation_survives_being_stored_as_axis_angle)`, `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:151 (test_a_vector_pair_survives_being_stored)`

#### `Point2Mapping.to_domain_object`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/orm/model.py:L466-L467`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/orm/model.py#L466-L467) (2 LOC)

```python
def to_domain_object(self) -> Point2
```

**Explanation (Inherited from `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.to_domain_object`):** Create a domain object from this instance.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `Point2` — The constructed domain object.

**Implementation Details:**
- Key calls: `Point2`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.to_domain_object) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.to_domain_object`
- Test references: `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:119 (test_rotation_survives_being_stored_as_axis_angle)`, `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:151 (test_a_vector_pair_survives_being_stored)`

### Class `Pose2DMapping`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/orm/model.py:L471-L496`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/orm/model.py#L471-L496) | **Bases:** `AlternativeMapping[Pose2D]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 2 test

The position of a `Pose2D` and its yaw, as the yaw evaluates in the world's
state when it is stored, and the frame it is expressed in.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `position` | `Point2` | *(required)* |  |
| `yaw` | `float` | *(required)* |  |
| `reference_frame` | `KinematicStructureEntity \| None` | `field(default=None, kw_only=True)` |  |

#### `Pose2DMapping.from_domain_object`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/orm/model.py:L482-L485`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/orm/model.py#L482-L485) (4 LOC)

```python
@classmethod
def from_domain_object(cls, *, obj: Pose2D)
```

**Explanation (Inherited from `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.from_domain_object`):** Create this from a domain object.

Do not create any DAOs here but the target DAO of `T`. The rest of the `to_dao`
algorithm will process the fields of the created instance.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `obj`: `Pose2D` — The source object.

**Returns:** A new instance of this mapping class.

**Implementation Details:**
- Key calls: `cls`, `float`, `obj.yaw.evaluate`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.from_domain_object) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.from_domain_object`
- Test references: `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:118 (test_rotation_survives_being_stored_as_axis_angle)`, `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:151 (test_a_vector_pair_survives_being_stored)`

#### `Pose2DMapping.to_domain_object`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/orm/model.py:L487-L492`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/orm/model.py#L487-L492) (6 LOC)

```python
def to_domain_object(self) -> Pose2D
```

**Explanation (Inherited from `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.to_domain_object`):** Create a domain object from this instance.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `Pose2D` — The constructed domain object.

**Implementation Details:**
- Key calls: `Pose2D`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.to_domain_object) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.to_domain_object`
- Test references: `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:119 (test_rotation_survives_being_stored_as_axis_angle)`, `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:151 (test_a_vector_pair_survives_being_stored)`

#### `Pose2DMapping.required_pre_build_classes`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/orm/model.py:L495-L496`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/orm/model.py#L495-L496) (2 LOC)

```python
@classmethod
def required_pre_build_classes(cls) -> list[type]
```

**Explanation (Inherited from `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.required_pre_build_classes`):** A list of other classes that have to be built before this one in the `from_dao`
algorithm.

The types inside the list are the domain types, not the data access objects nor
the alternative mappings.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `list[type]` — Returns `[Point2]`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.required_pre_build_classes) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.required_pre_build_classes`

### Class `TrimeshType`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/orm/model.py:L499-L516`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/orm/model.py#L499-L516) | **Bases:** `TypeDecorator` | **Class references:** 0 prod, 0 test

Type that casts fields that are of type `type` to their class name on serialization
and converts the name to the class itself through the globals on load.

#### `TrimeshType.process_bind_param`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/orm/model.py:L508-L510`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/orm/model.py#L508-L510) (3 LOC)

```python
def process_bind_param(self, value: trimesh.Trimesh, dialect)
```

**Explanation:** SQLAlchemy `TypeDecorator` bind hook that serializes a `trimesh.Trimesh` instance into binary STL bytes via `trimesh.exchange.stl.export_stl(value)` before writing to the database. Invoked implicitly by SQLAlchemy.

**Parameters:**
- `value`: `trimesh.Trimesh`
- `dialect`

**Implementation Details:**
- Key calls: `trimesh.exchange.stl.export_stl`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `TrimeshType.process_result_value`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/orm/model.py:L512-L516`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/orm/model.py#L512-L516) (5 LOC)

```python
def process_result_value(self, value: impl, dialect) -> trimesh.Trimesh | None
```

**Explanation:** SQLAlchemy `TypeDecorator` result hook that deserializes stored binary STL bytes back into a `trimesh.Trimesh` via `trimesh.exchange.stl.load_stl_binary(BytesIO(value))`, returning `None` if the column value is `None`.

**Parameters:**
- `value`: `impl`
- `dialect`

**Returns:** `trimesh.Trimesh | None`

**Implementation Details:**
- Key calls: `trimesh.Trimesh`, `trimesh.exchange.stl.load_stl_binary`, `BytesIO`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
