[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.specifications.connections`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/specifications/connections.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/specifications/connections.py) (350 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 6 classes, 0 top-level functions, 6 total functions/methods (6 active, 0 test-only, 0 unreferenced)

## Overview

Defines declarative `ConnectionSpecification` and `ConnectionSpecificationWithEndpoints` factories that materialize and attach connections (`connect`) or swap an entity's existing parent connection while preserving its current world pose (`reconnect`).

> **Module docstring:** Specifications of the connections that join two kinematic structure entities.

## Contents

- **Classes:** [`ConnectionSpecification`](#class-connectionspecification) (5 methods), [`FixedConnectionSpecification`](#class-fixedconnectionspecification) (0 methods), [`Connection6DoFSpecification`](#class-connection6dofspecification) (0 methods), [`ActiveConnection1DOFSpecification`](#class-activeconnection1dofspecification) (0 methods), [`ScrewAxisConnectionSpecification`](#class-screwaxisconnectionspecification) (0 methods), [`ConnectionSpecificationWithEndpoints`](#class-connectionspecificationwithendpoints) (1 methods)

## Classes

### Class `ConnectionSpecification`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/specifications/connections.py:L44-L232`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/specifications/connections.py#L44-L232) | **Bases:** `NamedSpecification`, `Generic[TConnection]`, `SubClassSafeGeneric`, `ABC` | **Decorators:** `@dataclass` | **Class references:** 37 prod, 7 test

World- and kinematic-structure-entity-independent description of a connection.

A connection joins two pre-existing entities, so it is *not* a
`SpawnSpecification` (which materializes an entity and its own parent connection). It is
materialized via `connect`, which takes the `child` to attach.

Each connection family is a concrete subclass that binds the connection type as its generic
parameter (e.g. `ConnectionSpecification[FixedConnection]`) and carries exactly the parameters
that family uses. Materializing a specification forwards those parameters to the connection type's
`semantic_digital_twin.world_description.world_entity.Connection.create_with_dofs`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `str \| None` | `field(default=None, kw_only=True)` | Optional connection name as a plain string.  If None, `create_with_dofs` auto-generates one from parent and child. Wrapped into a `PrefixedName` only at materialization time. |
| `connection_T_child` | `HomogeneousTransformationMatrix \| None` | `field(default=None, kw_only=True)` | Constant pose of the child relative to the connection frame, such as a door's centre relative to the hinge it swings on.  The connection moves about its own frame, so a child placed away from it swings or slides around that frame rather than around its own origin. Identity if None. |

#### `ConnectionSpecification.connection_type`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/specifications/connections.py:L80-L86`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/specifications/connections.py#L80-L86) (7 LOC)

```python
@property
def connection_type(self) -> type[TConnection]
```

**Explanation:** The connection type this specification materializes, from its bound generic
parameter.

**Returns:** `type[TConnection]` — Returns `connection_type`.

**Implementation Details:**
- Key calls: `get_generic_type_parameters`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 5)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/specifications/connections.py:216 (ConnectionSpecification.connect)`
- Test references: `test/semantic_digital_twin_test/test_specifications.py:1134 (test_fixed_connection_spec_binds_type_without_params)`, `test/semantic_digital_twin_test/test_specifications.py:1140 (test_connection_6dof_spec_binds_type_without_params)`, `test/semantic_digital_twin_test/test_specifications.py:1153 (test_active_1dof_spec_captures_parameters)`, `test/semantic_digital_twin_test/test_specifications.py:1163 (test_active_1dof_spec_defaults)`, `test/semantic_digital_twin_test/test_specifications.py:1211 (test_spec_kwargs_match_create_with_dofs_signature)`

#### `ConnectionSpecification._create_with_dofs_kwargs`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/specifications/connections.py:L88-L111`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/specifications/connections.py#L88-L111) (24 LOC)

```python
def _create_with_dofs_kwargs(self) -> dict[str, Any]
```

**Explanation:** Forward the parameters the connection family declares to `create_with_dofs`.

The fields every connection specification shares are applied by `connect`
itself, so they are not forwarded.

**Returns:** `dict[str, Any]` — The connection parameters, keyed by `create_with_dofs` parameter name.

**Implementation Details:**
- Key calls: `cast`, `vars`, `DataclassOnlyIntrospector().discover`, `DataclassOnlyIntrospector`, `type`, `fields`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/specifications/connections.py:229 (ConnectionSpecification.connect)`
- Test references: `test/semantic_digital_twin_test/test_specifications.py:1135 (test_fixed_connection_spec_binds_type_without_params)`, `test/semantic_digital_twin_test/test_specifications.py:1141 (test_connection_6dof_spec_binds_type_without_params)`, `test/semantic_digital_twin_test/test_specifications.py:1164 (test_active_1dof_spec_defaults)`, `test/semantic_digital_twin_test/test_specifications.py:1213 (test_spec_kwargs_match_create_with_dofs_signature)`

#### `ConnectionSpecification.parent_T_connection_for_child_at`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/specifications/connections.py:L113-L127`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/specifications/connections.py#L113-L127) (15 LOC)

```python
def parent_T_connection_for_child_at(self, parent_T_child: HomogeneousTransformationMatrix) -> HomogeneousTransformationMatrix
```

**Explanation:** Compute where the connection frame has to sit so that the child is at
`parent_T_child` while the connection is at its zero position.

**Parameters:**
- `parent_T_child`: `HomogeneousTransformationMatrix` — The pose the child should have relative to the parent.

**Returns:** `HomogeneousTransformationMatrix` — The placement of the connection frame in the parent frame.

**Implementation Details:**
- Key calls: `HomogeneousTransformationMatrix`, `(parent_T_child @ self.connection_T_child.inverse()).evaluate`, `self.connection_T_child.inverse`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/specifications/connections.py:155 (ConnectionSpecification.reconnect)`, `semantic_digital_twin/src/semantic_digital_twin/specifications/kinematic_structure_entities.py:157 (KinematicStructureEntitySpecification.attach_and_spawn_children)`

#### `ConnectionSpecification.reconnect`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/specifications/connections.py:L129-L171`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/specifications/connections.py#L129-L171) (43 LOC)

```python
def reconnect(self, world: World, child: KinematicStructureEntity) -> TConnection
```

**Explanation:** Replaces `child.parent_connection` under the same `parent` while keeping `child`'s entire branch stationary in its current pose: queries `parent_T_child`, removes the old connection, connects the new specification, solves for the exact `parent_T_connection_expression` offset so the connection's initial position yields `parent_T_child`, and commits the placed connection inside `world.modify_world()`.

**Contract (Docstring):** Replace the connection `child` hangs from with one built from this
specification, under the same parent.

The child, and with it its whole branch, keeps its current pose: the new
connection's frame is placed so that the child stays where it is while the
connection is at its initial position, which its limits or offset may move away
from zero. The degrees of freedom of the replaced connection are released when
the outermost world modification block exits.

**Parameters:**
- `world`: `World` — The world the child lives in.
- `child`: `KinematicStructureEntity` — The kinematic structure entity whose parent connection is replaced.

**Returns:** `TConnection` — The new connection.

**Implementation Details:**
- Key calls: `world.modify_world`, `world.remove_connection`, `self.connect`, `self.parent_T_connection_for_child_at`, `connection.copy_with_new_parent`, `HomogeneousTransformationMatrix`, `(parent_T_child @ connection.origin_expression.inverse() @ connection.parent_T_connection_expression).evaluate`, `connection.origin_expression.inverse`, `world.add_connection`, `world.compute_forward_kinematics`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 5)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:683 (HasMovableJoint.mount_on_movable_joint)`
- Test references: `test/semantic_digital_twin_test/test_specifications.py:1437 (test_reconnect_keeps_the_child_and_its_branch_where_they_are)`, `test/semantic_digital_twin_test/test_specifications.py:1455 (test_reconnect_swings_the_child_about_the_new_connection_frame)`, `test/semantic_digital_twin_test/test_specifications.py:1503 (test_reconnect_keeps_the_child_where_it_is_when_the_joint_starts_away_from_zero)`, `test/semantic_digital_twin_test/test_specifications.py:1521 (test_reconnect_keeps_the_name_of_the_specification)`, `test/semantic_digital_twin_test/test_specifications.py:1540 (test_reconnect_releases_the_degrees_of_freedom_of_the_replaced_connection)`

#### `ConnectionSpecification.connect`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/specifications/connections.py:L173-L232`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/specifications/connections.py#L173-L232) (60 LOC)

```python
def connect(self, world: World, child: KinematicStructureEntity, parent: KinematicStructureEntity | None=None, parent_T_connection: HomogeneousTransformationMatrix | None=None, name: str | None=None) -> TConnection
```

**Explanation:** Resolves `parent` (defaulting to `world.root`, raising `MissingConnectionParentError` if `None`), binds reference/child frames on `parent_T_connection` and `connection_T_child`, and inside `world.modify_world()` materializes the connection and its DOFs via `self.connection_type.create_with_dofs` before adding it to `world`.

**Contract (Docstring):** Materialize the connection between `parent` and `child` and add it to the
world.

A connection joins two pre-existing entities, so the child it connects is
mandatory. If `parent` is omitted, `world.root` is used.

**Parameters:**
- `world`: `World` — The world the connection is added to.
- `child`: `KinematicStructureEntity` — The kinematic structure entity that becomes the connection's child.
- `parent`: `KinematicStructureEntity | None` = `None` — The kinematic structure entity that becomes the connection's parent. If None, `world.root` is used.
- `parent_T_connection`: `HomogeneousTransformationMatrix | None` = `None` — Placement of the connection in the parent frame. Identity if None.
- `name`: `str | None` = `None` — Overrides the specification's own name. If None, the spec's name is used.

**Returns:** `TConnection` — The materialized connection.

**Implementation Details:**
- Key calls: `world.modify_world`, `self.connection_type.create_with_dofs`, `self._resolved_name`, `self.connection_T_child.copy_with_new_reference_frames`, `self._create_with_dofs_kwargs`, `world.add_connection`, `parent_T_connection.copy_with_new_reference_frames`, `HomogeneousTransformationMatrix`, `MissingConnectionParentError`
- Raises: `MissingConnectionParentError` (If no parent is given and the world has no root.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 37, tests: 12)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/specifications/connections.py:151 (ConnectionSpecification.reconnect)`, `semantic_digital_twin/src/semantic_digital_twin/specifications/connections.py:345 (ConnectionSpecificationWithEndpoints.connect)`, `semantic_digital_twin/src/semantic_digital_twin/specifications/kinematic_structure_entities.py:153 (KinematicStructureEntitySpecification.attach_and_spawn_children)`
- Test references: `test/semantic_digital_twin_test/test_specifications.py:1224 (test_connection_spec_connect_fixed)`, `test/semantic_digital_twin_test/test_specifications.py:1235 (test_connection_spec_connect_defaults_parent_to_root)`, `test/semantic_digital_twin_test/test_specifications.py:1243 (test_connection_spec_connect_active_forwards_kwargs)`, `test/semantic_digital_twin_test/test_specifications.py:1272 (test_connection_spec_connect_applies_dynamics)`, `test/semantic_digital_twin_test/test_specifications.py:1278 (test_screw_connection_spec_connect_forwards_pitch)` (+7 more)

### Class `FixedConnectionSpecification`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/specifications/connections.py:L236-L243`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/specifications/connections.py#L236-L243) | **Bases:** `ConnectionSpecification[FixedConnection]` | **Decorators:** `@dataclass` | **Class references:** 10 prod, 10 test

Declares a rigid
`semantic_digital_twin.world_description.connections.FixedConnection`.

Use this when two entities should keep a constant relative pose and never move with
respect to each other.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Connection6DoFSpecification`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/specifications/connections.py:L247-L254`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/specifications/connections.py#L247-L254) | **Bases:** `ConnectionSpecification[Connection6DoF]` | **Decorators:** `@dataclass` | **Class references:** 8 prod, 8 test

Declares a free-floating
`semantic_digital_twin.world_description.connections.Connection6DoF`.

Use this when an entity may move and rotate freely relative to its parent, such as
an object resting in the world that is not rigidly attached to anything.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ActiveConnection1DOFSpecification`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/specifications/connections.py:L258-L284`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/specifications/connections.py#L258-L284) | **Bases:** `ConnectionSpecification[TConnection]`, `ABC` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 3 test

Specification for a single-DoF active connection.

Concrete leaf subclasses bind the connection type as their generic parameter (e.g.
prismatic or revolute).

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `multiplier` | `float` | `1.0` | Scaling factor applied to the degree of freedom's motion. |
| `offset` | `float` | `0.0` | Constant offset applied to the degree of freedom's motion. |
| `dof_limits` | `DegreeOfFreedomLimits \| None` | `None` | Limits for the generated degree of freedom. |
| `dynamics` | `JointDynamics` | `field(default_factory=JointDynamics)` | The dynamic properties of the connection, such as its damping and friction. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ScrewAxisConnectionSpecification`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/specifications/connections.py:L288-L302`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/specifications/connections.py#L288-L302) | **Bases:** `ActiveConnection1DOFSpecification[ScrewAxisConnection]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 24 prod, 50 test

Declares a
`semantic_digital_twin.world_description.connections.ScrewAxisConnection`:
a door swinging on its hinge, a drawer sliding in or out, or a cap turning on the
thread of its bottle, depending on its `screw_axis`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `screw_axis` | `ScrewAxis` | *(required)* | How the child's pose changes per unit of position, see `semantic_digital_twin.world_description.connections.ScrewAxisConnection.screw_axis`. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ConnectionSpecificationWithEndpoints`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/specifications/connections.py:L309-L350`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/specifications/connections.py#L309-L350) | **Decorators:** `@dataclass` | **Class references:** 8 prod, 0 test

A connection specification together with the two bodies it joins and where it sits
on the parent, as world description formats state a joint.

Unlike a `ConnectionSpecification`, it is bound to concrete bodies, so it
can be validated in full before any world is modified.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `connection_specification` | `ConnectionSpecification` | *(required)* | The connection the joint becomes. |
| `parent` | `Body` | *(required)* | The body the joint moves the child relative to. |
| `child` | `Body` | *(required)* | The body the joint moves. |
| `parent_T_connection` | `HomogeneousTransformationMatrix` | *(required)* | The pose of the joint relative to the parent body. |

#### `ConnectionSpecificationWithEndpoints.connect`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/specifications/connections.py:L338-L350`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/specifications/connections.py#L338-L350) (13 LOC)

```python
def connect(self, world: World) -> Connection
```

**Explanation:** Forwards `self.parent`, `self.child`, and `self.parent_T_connection` to `self.connection_specification.connect(world, ...)` to add the specified joint into `world`.

**Contract (Docstring):** Add the connection this joint becomes to `world`.

**Parameters:**
- `world`: `World` — The world holding `parent` and `child`.

**Returns:** `Connection` — The added connection.

**Implementation Details:**
- Key calls: `self.connection_specification.connect`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (34 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 37, tests: 0)
- Polymorphic/dynamic production references: `cramph/src/cramph/plotters/statechart_inspector.py:96 (DotGraphViewer.__init__)`, `cramph/src/cramph/plotters/statechart_inspector.py:117 (DotGraphViewer.setup_topic_refresh_timer)`, `cramph/src/cramph/plotters/statechart_inspector.py:152 (DotGraphViewer.setup_gui_components)`, `cramph/src/cramph/plotters/statechart_inspector.py:159 (DotGraphViewer.setup_navigation_buttons)`, `cramph/src/cramph/plotters/statechart_inspector.py:163 (DotGraphViewer.setup_navigation_buttons)`, `cramph/src/cramph/plotters/statechart_inspector.py:167 (DotGraphViewer.setup_navigation_buttons)` (+31 more)
