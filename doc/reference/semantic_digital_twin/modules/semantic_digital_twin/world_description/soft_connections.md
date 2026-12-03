[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.world_description.soft_connections`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/soft_connections.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/soft_connections.py) (373 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 2 classes, 0 top-level functions, 11 total functions/methods (11 active, 0 test-only, 0 unreferenced)

## Overview

Implements continuum/soft-robot kinematic connections (`PiecewiseConstantCurvatureConnection` and `CosseratRodConnection`) that compile shared strain/curvature DOFs into symbolic CasADi 4x4 forward-kinematics transforms.

## Contents

- **Classes:** [`PiecewiseConstantCurvatureConnection`](#class-piecewiseconstantcurvatureconnection) (5 methods), [`CosseratRodConnection`](#class-cosseratrodconnection) (5 methods)

## Classes

### Class `PiecewiseConstantCurvatureConnection`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/soft_connections.py:L22-L176`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/soft_connections.py#L22-L176) | **Bases:** `Connection` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 2 prod, 6 test

A continuum connection based on the Piecewise Constant Curvature (PCC) model.

Models the segment as a perfect circular arc using a closed-form geometric mapping.
Assumes constant curvature throughout the segment length. It is suitable for
modeling soft robots where bending is approximately uniform.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `kappa_dof_id` | `UUID` | `field(kw_only=True)` | UUID of the Degree of Freedom representing curvature (kappa = 1/radius). |
| `phi_dof_id` | `UUID` | `field(kw_only=True)` | UUID of the Degree of Freedom representing the plane of bending. |
| `segment_length` | `float` | `field(kw_only=True)` | The physical arc length of this specific segment. |

#### `PiecewiseConstantCurvatureConnection.to_json`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/soft_connections.py:L44-L49`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/soft_connections.py#L44-L49) (6 LOC)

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
- Key calls: `to_json`, `super().to_json`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.world_description.world_entity.Connection.to_json, semantic_digital_twin.world_description.world_entity.WorldEntityWithID.to_json, krrood.adapters.json_serializer.SubclassJSONSerializer.to_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `semantic_digital_twin.world_description.world_entity.Connection.to_json`, `semantic_digital_twin.world_description.world_entity.WorldEntityWithID.to_json`, `krrood.adapters.json_serializer.SubclassJSONSerializer.to_json`
- Test references: `test/semantic_digital_twin_test/test_connections/test_soft_connections.py:289 (TestSoftConnectionRebuilding.test_a_piecewise_constant_curvature_segment_survives_a_json_round_trip)`, `test/semantic_digital_twin_test/test_connections/test_soft_connections.py:303 (TestSoftConnectionRebuilding.test_a_cosserat_rod_segment_survives_a_json_round_trip)`

#### `PiecewiseConstantCurvatureConnection._from_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/soft_connections.py:L52-L67`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/soft_connections.py#L52-L67) (16 LOC)

```python
@classmethod
def _from_json(cls, data: dict[str, Any], **kwargs) -> Self
```

**Explanation (Inherited from `semantic_digital_twin.world_description.world_entity.WorldEntityWithID._from_json`):** .. warn::

    This will not work if any of the classes' fields have a type UUID or some container of UUID.
    Whenever this happens, the UUIDs are resolved to WorldEntityWithID objects, which leads to undefined
    behavior.

Deserializes and reconstructs an instance from a JSON dictionary payload.

**Parameters:**
- `data`: `dict[str, Any]`
- `**kwargs`

**Returns:** `Self` — Returns `cls(name=from_json(data['name']), parent=tracker.get(key=from_json(data['parent_id'])), child=tracker.get(key=from_json(data['child_id'])), parent_T_connection_expression=from_json`.

**Implementation Details:**
- Key calls: `cls`, `from_json`, `tracker.get`, `WorldEntityWithIDKwargsTracker.from_kwargs`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.world_description.world_entity.WorldEntityWithID._from_json, krrood.adapters.json_serializer.SubclassJSONSerializer._from_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.world_description.world_entity.Connection._from_json`, `semantic_digital_twin.world_description.world_entity.WorldEntityWithID._from_json`, `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`

#### `PiecewiseConstantCurvatureConnection.create_with_dofs`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/soft_connections.py:L70-L114`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/soft_connections.py#L70-L114) (45 LOC)

```python
@classmethod
def create_with_dofs(cls, *, world: World, parent: KinematicStructureEntity, child: KinematicStructureEntity, name: PrefixedName | None=None, parent_T_connection_expression: HomogeneousTransformationMatrix | None=None, connection_T_child_expression: HomogeneousTransformationMatrix | None=None, kappa_dof_id: UUID, phi_dof_id: UUID, segment_length: float) -> Self
```

**Explanation:** Factory classmethod that instantiates a `PiecewiseConstantCurvatureConnection` referencing pre-existing curvature (`kappa_dof_id`) and bending-plane (`phi_dof_id`) DOF UUIDs in `world` along with `segment_length`. Sharing DOF IDs across segments allows multiple segments of a soft continuum section to deform jointly.

**Contract (Docstring):** Instantiate a PCC connection from degrees of freedom that already exist in
`world`.

> **Note:** The curvature and bending-plane degrees of freedom are shared by every
    segment of a section, so they are created by the caller and referenced by id
    here instead of being generated per segment.

**Parameters:**
- `world`: `World` — The world holding the referenced degrees of freedom.
- `parent`: `KinematicStructureEntity` — Parent of the connection.
- `child`: `KinematicStructureEntity` — Child of the connection.
- `name`: `PrefixedName | None` = `None` — Name of the connection. If `None`, a default is generated from parent and child.
- `parent_T_connection_expression`: `HomogeneousTransformationMatrix | None` = `None` — Constant pose of the connection relative to its parent.
- `connection_T_child_expression`: `HomogeneousTransformationMatrix | None` = `None` — Constant pose of the child relative to the connection.
- `kappa_dof_id`: `UUID` — Id of the degree of freedom representing curvature.
- `phi_dof_id`: `UUID` — Id of the degree of freedom representing the plane of bending.
- `segment_length`: `float` — The physical arc length of this segment.

**Returns:** `Self` — The created connection.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.world_description.world_entity.Connection.create_with_dofs) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `semantic_digital_twin.world_description.world_entity.Connection.create_with_dofs`
- Test references: `test/semantic_digital_twin_test/test_connections/test_soft_connections.py:136 (TestSoftConnectionFactories.test_piecewise_constant_curvature_factory_applies_placement)`, `test/semantic_digital_twin_test/test_worlds/test_copies_keep_simulator_properties.py:369 (connect_with_dofs)`

#### `PiecewiseConstantCurvatureConnection.add_to_world`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/soft_connections.py:L116-L166`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/soft_connections.py#L116-L166) (51 LOC)

```python
def add_to_world(self, *, world: World)
```

**Explanation:** Registers the PCC connection in `world` and builds its symbolic CasADi 4x4 homogeneous transform `self._kinematics` from `kappa_dof` and `phi_dof` position variables and `segment_length` (`theta = kappa * length`). Uses `sm.if_else` for singularity handling when `abs(kappa) < 1e-8` (straight segment returning `(0, 0, length)`), otherwise applying standard constant-curvature arc kinematics.

**Contract (Docstring):** Defines the symbolic transformation matrix for the PCC segment.

**Parameters:**
- `world`: `World` — The world this entity becomes part of.

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self._kinematics`
- Key calls: `HomogeneousTransformationMatrix`, `sm.vstack`, `sm.hstack`, `sm.sin`, `sm.cos`, `sm.if_else`, `sm.abs`, `world.get_degree_of_freedom_by_id`, `super().add_to_world`, `super`
- Raises: `AlreadyBelongsToAWorldError` (If this entity belongs to another world, which has to release it first. Re-registering it would leave it in the previous world's lookup table under a world it no longer reports.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.world_description.world_entity.WorldEntity.add_to_world) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.world_description.world_entity.WorldEntity.add_to_world`

#### `PiecewiseConstantCurvatureConnection.active_dofs`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/soft_connections.py:L169-L176`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/soft_connections.py#L169-L176) (8 LOC)

```python
@property
def active_dofs(self)
```

**Explanation:** Returns the list of degrees of freedom controlling this PCC segment.

**Returns:** Returns `[self._world.get_degree_of_freedom_by_id(self.kappa_dof_id), self._world.get_degree_of_freedom_by_id(self.phi_dof_id)]`.

**Implementation Details:**
- Key calls: `self._world.get_degree_of_freedom_by_id`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.world_description.world_entity.Connection.active_dofs) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `semantic_digital_twin.world_description.world_entity.Connection.active_dofs`
- Test references: `test/semantic_digital_twin_test/test_connections/test_soft_connections.py:152 (TestSoftConnectionFactories.test_piecewise_constant_curvature_factory_applies_placement)`

### Class `CosseratRodConnection`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/soft_connections.py:L180-L373`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/soft_connections.py#L180-L373) | **Bases:** `Connection` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 2 prod, 6 test

A connection implementing Cosserat Rod Theory.

Treats the soft segment as an elastic rod that can bend, twist, and extend. Unlike
PCC, this model also supports torsion and non-circular bending shapes. Kinematics
are computed using 4th-order Runge-Kutta (RK4) numerical integration.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `bending_x_dof_id` | `UUID` | `field(kw_only=True)` | UUID of the Degree of Freedom for the bending rate around the X-axis (ux). |
| `bending_y_dof_id` | `UUID` | `field(kw_only=True)` | UUID of the Degree of Freedom for the bending rate around the Y-axis (uy). |
| `torsion_dof_id` | `UUID` | `field(kw_only=True)` | UUID of the Degree of Freedom for the twisting rate around the Z-axis (uz). |
| `extension_dof_id` | `UUID` | `field(kw_only=True)` | UUID of the Degree of Freedom for the linear stretching rate along the Z-axis (vz). |
| `segment_length` | `float` | `field(kw_only=True)` | The intrinsic rest length of the rod segment. |

#### `CosseratRodConnection.to_json`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/soft_connections.py:L214-L221`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/soft_connections.py#L214-L221) (8 LOC)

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
- Key calls: `to_json`, `super().to_json`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.world_description.world_entity.Connection.to_json, semantic_digital_twin.world_description.world_entity.WorldEntityWithID.to_json, krrood.adapters.json_serializer.SubclassJSONSerializer.to_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `semantic_digital_twin.world_description.world_entity.Connection.to_json`, `semantic_digital_twin.world_description.world_entity.WorldEntityWithID.to_json`, `krrood.adapters.json_serializer.SubclassJSONSerializer.to_json`
- Test references: `test/semantic_digital_twin_test/test_connections/test_soft_connections.py:289 (TestSoftConnectionRebuilding.test_a_piecewise_constant_curvature_segment_survives_a_json_round_trip)`, `test/semantic_digital_twin_test/test_connections/test_soft_connections.py:303 (TestSoftConnectionRebuilding.test_a_cosserat_rod_segment_survives_a_json_round_trip)`

#### `CosseratRodConnection._from_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/soft_connections.py:L224-L241`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/soft_connections.py#L224-L241) (18 LOC)

```python
@classmethod
def _from_json(cls, data: dict[str, Any], **kwargs) -> Self
```

**Explanation (Inherited from `semantic_digital_twin.world_description.world_entity.WorldEntityWithID._from_json`):** .. warn::

    This will not work if any of the classes' fields have a type UUID or some container of UUID.
    Whenever this happens, the UUIDs are resolved to WorldEntityWithID objects, which leads to undefined
    behavior.

Deserializes and reconstructs an instance from a JSON dictionary payload.

**Parameters:**
- `data`: `dict[str, Any]`
- `**kwargs`

**Returns:** `Self` — Returns `cls(name=from_json(data['name']), parent=tracker.get(key=from_json(data['parent_id'])), child=tracker.get(key=from_json(data['child_id'])), parent_T_connection_expression=from_json`.

**Implementation Details:**
- Key calls: `cls`, `from_json`, `tracker.get`, `WorldEntityWithIDKwargsTracker.from_kwargs`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.world_description.world_entity.WorldEntityWithID._from_json, krrood.adapters.json_serializer.SubclassJSONSerializer._from_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.world_description.world_entity.Connection._from_json`, `semantic_digital_twin.world_description.world_entity.WorldEntityWithID._from_json`, `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`

#### `CosseratRodConnection.create_with_dofs`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/soft_connections.py:L244-L298`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/soft_connections.py#L244-L298) (55 LOC)

```python
@classmethod
def create_with_dofs(cls, *, world: World, parent: KinematicStructureEntity, child: KinematicStructureEntity, name: PrefixedName | None=None, parent_T_connection_expression: HomogeneousTransformationMatrix | None=None, connection_T_child_expression: HomogeneousTransformationMatrix | None=None, bending_x_dof_id: UUID, bending_y_dof_id: UUID, torsion_dof_id: UUID, extension_dof_id: UUID, segment_length: float) -> Self
```

**Explanation:** Factory classmethod that instantiates a `CosseratRodConnection` referencing pre-existing strain DOF UUIDs (`bending_x_dof_id`, `bending_y_dof_id`, `torsion_dof_id`, `extension_dof_id`) in `world` and `segment_length`. Strain DOFs are created once per continuum section and shared across its segments.

**Contract (Docstring):** Instantiate a Cosserat rod connection from degrees of freedom that already exist
in `world`.

> **Note:** The strain degrees of freedom are shared by every segment of a section,
    so they are created by the caller and referenced by id here instead of being
    generated per segment.

**Parameters:**
- `world`: `World` — The world holding the referenced degrees of freedom.
- `parent`: `KinematicStructureEntity` — Parent of the connection.
- `child`: `KinematicStructureEntity` — Child of the connection.
- `name`: `PrefixedName | None` = `None` — Name of the connection. If `None`, a default is generated from parent and child.
- `parent_T_connection_expression`: `HomogeneousTransformationMatrix | None` = `None` — Constant pose of the connection relative to its parent.
- `connection_T_child_expression`: `HomogeneousTransformationMatrix | None` = `None` — Constant pose of the child relative to the connection.
- `bending_x_dof_id`: `UUID` — Id of the degree of freedom for the bending rate around the x axis.
- `bending_y_dof_id`: `UUID` — Id of the degree of freedom for the bending rate around the y axis.
- `torsion_dof_id`: `UUID` — Id of the degree of freedom for the twisting rate around the z axis.
- `extension_dof_id`: `UUID` — Id of the degree of freedom for the stretching rate along the z axis.
- `segment_length`: `float` — The intrinsic rest length of this rod segment.

**Returns:** `Self` — The created connection.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.world_description.world_entity.Connection.create_with_dofs) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `semantic_digital_twin.world_description.world_entity.Connection.create_with_dofs`
- Test references: `test/semantic_digital_twin_test/test_connections/test_soft_connections.py:169 (TestSoftConnectionFactories.test_cosserat_rod_factory_applies_placement)`, `test/semantic_digital_twin_test/test_worlds/test_copies_keep_simulator_properties.py:369 (connect_with_dofs)`

#### `CosseratRodConnection.add_to_world`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/soft_connections.py:L300-L361`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/soft_connections.py#L300-L361) (62 LOC)

```python
def add_to_world(self, *, world: World)
```

**Explanation:** Registers the Cosserat rod connection in `world` and constructs its symbolic CasADi 4x4 transform `self._kinematics` by integrating the 6D strain vector `xi = [bending_x, bending_y, torsion, 0, 0, extension]` via its `se(3)` Lie-algebra `hat_operator` using 10-step 4th-order Runge-Kutta (RK4) integration over `self.segment_length`.

**Contract (Docstring):** Integrates the Cosserat differential equations along the length of the segment
to compute the child's pose relative to the parent.

**Parameters:**
- `world`: `World` — The world this entity becomes part of.

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self._kinematics`
- Key calls: `HomogeneousTransformationMatrix`, `range`, `hat_operator`, `sm.Matrix.eye`, `sm.Vector`, `world.get_degree_of_freedom_by_id`, `super().add_to_world`, `super`
- Raises: `AlreadyBelongsToAWorldError` (If this entity belongs to another world, which has to release it first. Re-registering it would leave it in the previous world's lookup table under a world it no longer reports.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.world_description.world_entity.WorldEntity.add_to_world) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.world_description.world_entity.WorldEntity.add_to_world`

##### `CosseratRodConnection.add_to_world.<locals>.hat_operator`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/soft_connections.py:L320-L342`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/soft_connections.py#L320-L342) (23 LOC)

```python
def hat_operator(strain_vector: sm.Vector) -> sm.Matrix
```

**Explanation:** Maps a 6D strain vector to a 4x4 se(3) Lie Algebra matrix.

This matrix represents the local derivative of the transformation along the
rod's length.

**Parameters:**
- `strain_vector`: `sm.Vector`

**Returns:** `sm.Matrix` — Returns `sm.vstack([sm.hstack([0, -angular_strain[2], angular_strain[1], linear_strain[0]]), sm.hstack([angular_strain[2], 0, -angular_strain[0], linear_strain[1]]), sm.hstack([-angular_str`.

**Implementation Details:**
- Key calls: `sm.vstack`, `sm.hstack`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `add_to_world` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `CosseratRodConnection.active_dofs`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/soft_connections.py:L364-L373`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/soft_connections.py#L364-L373) (10 LOC)

```python
@property
def active_dofs(self)
```

**Explanation:** Returns the list of degrees of freedom controlling this rod segment.

**Returns:** Returns `[self._world.get_degree_of_freedom_by_id(self.bending_x_dof_id), self._world.get_degree_of_freedom_by_id(self.bending_y_dof_id), self._world.get_degree_of_freedom_by_id(self.torsio`.

**Implementation Details:**
- Key calls: `self._world.get_degree_of_freedom_by_id`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.world_description.world_entity.Connection.active_dofs) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `semantic_digital_twin.world_description.world_entity.Connection.active_dofs`
- Test references: `test/semantic_digital_twin_test/test_connections/test_soft_connections.py:152 (TestSoftConnectionFactories.test_piecewise_constant_curvature_factory_applies_placement)`
