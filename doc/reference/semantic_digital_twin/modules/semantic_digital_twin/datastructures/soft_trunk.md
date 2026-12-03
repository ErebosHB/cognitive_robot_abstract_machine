[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.datastructures.soft_trunk`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/soft_trunk.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/soft_trunk.py) (425 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 6 classes, 0 top-level functions, 11 total functions/methods (9 active, 2 test-only, 0 unreferenced)

## Overview

Implements `SoftTrunk` continuum-robot models and section descriptors (`PiecewiseConstantCurvatureSection`, `CosseratRodSection`, `SoftArm`, `SoftEndEffector`) with world-building factories for both Piecewise Constant Curvature (PCC) and Cosserat Rod kinematic approximations.

## Contents

- **Classes:** [`SoftTrunkSection`](#class-softtrunksection) (0 methods), [`PiecewiseConstantCurvatureSection`](#class-piecewiseconstantcurvaturesection) (0 methods), [`CosseratRodSection`](#class-cosseratrodsection) (0 methods), [`SoftEndEffector`](#class-softendeffector) (5 methods), [`SoftArm`](#class-softarm) (3 methods), [`SoftTrunk`](#class-softtrunk) (3 methods)

## Classes

### Class `SoftTrunkSection`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/soft_trunk.py:L33-L47`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/soft_trunk.py#L33-L47) | **Decorators:** `@dataclass` | **Class references:** 2 prod, 13 test

Encapsulates the physical and visual properties of a single soft section.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `length` | `float` | *(required)* | The rest length of the section in meters. |
| `radius` | `float` | *(required)* | The radius of the cylinder representing the section's volume. |
| `resolution` | `int` | *(required)* | The number of discrete rigid segments used to approximate the continuous curve. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PiecewiseConstantCurvatureSection`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/soft_trunk.py:L51-L67`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/soft_trunk.py#L51-L67) | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

The degrees of freedom one section of a piecewise constant curvature trunk bends
with.

Every segment of the section shares them, so the whole section bends as one arc.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `curvature` | `DegreeOfFreedom` | *(required)* | Curvature of that arc, as the reciprocal of its radius. |
| `bending_plane` | `DegreeOfFreedom` | *(required)* | Angle of the plane the section bends in. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `CosseratRodSection`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/soft_trunk.py:L71-L97`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/soft_trunk.py#L71-L97) | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

The strain degrees of freedom one section of a Cosserat rod trunk deforms with.

Every segment of the section shares them, so the whole section deforms at the same
rate.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `bending_x` | `DegreeOfFreedom` | *(required)* | Bending rate around the local x axis. |
| `bending_y` | `DegreeOfFreedom` | *(required)* | Bending rate around the local y axis. |
| `torsion` | `DegreeOfFreedom` | *(required)* | Twisting rate around the local z axis. |
| `extension` | `DegreeOfFreedom` | *(required)* | Stretching rate along the local z axis. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SoftEndEffector`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/soft_trunk.py:L101-L122`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/soft_trunk.py#L101-L122) | **Bases:** `EndEffector` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 2 prod, 2 test

Concrete implementation of EndEffector for soft robots.

#### `SoftEndEffector.approach_axis`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/soft_trunk.py:L107-L108`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/soft_trunk.py#L107-L108) (2 LOC)

```python
@property
def approach_axis(self) -> Vector3
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.EndEffector.approach_axis`):** The direction the gripper travels toward an object, expressed in
`tool_frame`.

It is the x-axis of the grasp frame
`semantic_digital_twin.semantic_annotations.mixins.IsGraspable.grasp_candidates`
describes.

Read-only property returning `Vector3.X(reference_frame=self.tool_frame)`.

**Returns:** `Vector3` — Returns `Vector3.X(reference_frame=self.tool_frame)`.

**Implementation Details:**
- Key calls: `Vector3.X`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.EndEffector.approach_axis) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.EndEffector.approach_axis`

#### `SoftEndEffector.closing_axis`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/soft_trunk.py:L111-L112`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/soft_trunk.py#L111-L112) (2 LOC)

```python
@property
def closing_axis(self) -> Vector3
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.EndEffector.closing_axis`):** The axis the fingers close along, expressed in `tool_frame`.

It is the y-axis of the grasp frame
`semantic_digital_twin.semantic_annotations.mixins.IsGraspable.grasp_candidates`
describes, and has to be perpendicular to `approach_axis`.

Read-only property returning `Vector3.Y(reference_frame=self.tool_frame)`.

**Returns:** `Vector3` — Returns `Vector3.Y(reference_frame=self.tool_frame)`.

**Implementation Details:**
- Key calls: `Vector3.Y`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.EndEffector.closing_axis) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.EndEffector.closing_axis`

#### `SoftEndEffector.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/soft_trunk.py:L115-L116`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/soft_trunk.py#L115-L116) (2 LOC)

```python
@classmethod
def setup_default_configuration_in_world_below_robot_root(cls, robot_root)
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`):** Sets up a default configuration of this robot part in the world, below the given
robot root.

This is used to set up a default configuration of the robot part in the world
after parsing a URDF.

No-op / placeholder implementation (`pass`, `...`, or `NotImplementedError`).

**Parameters:**
- `robot_root`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

#### `SoftEndEffector.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/soft_trunk.py:L118-L119`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/soft_trunk.py#L118-L119) (2 LOC)

```python
def setup_hardware_interfaces(self)
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`):** Sets up a default hardware interface for this robot part by setting the
has_hardware_interface flag to True for relevant connections of this robot part.

Implement as "pass" if this robot part does not have any hardware interfaces.

No-op / placeholder implementation (`pass`, `...`, or `NotImplementedError`).

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`

#### `SoftEndEffector.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/soft_trunk.py:L121-L122`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/soft_trunk.py#L121-L122) (2 LOC)

```python
def setup_joint_states(self) -> list
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`):** Sets up default joint states for this robot part.

Implement as "return []" if this robot part does not have any important joint
states.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `list` — Returns `[]`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`

### Class `SoftArm`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/soft_trunk.py:L126-L139`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/soft_trunk.py#L126-L139) | **Bases:** `Arm` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 2 prod, 2 test

Concrete implementation of Arm for soft robots.

#### `SoftArm.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/soft_trunk.py:L132-L133`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/soft_trunk.py#L132-L133) (2 LOC)

```python
@classmethod
def setup_default_configuration_in_world_below_robot_root(cls, robot_root)
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`):** Sets up a default configuration of this robot part in the world, below the given
robot root.

This is used to set up a default configuration of the robot part in the world
after parsing a URDF.

No-op / placeholder implementation (`pass`, `...`, or `NotImplementedError`).

**Parameters:**
- `robot_root`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

#### `SoftArm.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/soft_trunk.py:L135-L136`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/soft_trunk.py#L135-L136) (2 LOC)

```python
def setup_hardware_interfaces(self)
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`):** Sets up a default hardware interface for this robot part by setting the
has_hardware_interface flag to True for relevant connections of this robot part.

Implement as "pass" if this robot part does not have any hardware interfaces.

No-op / placeholder implementation (`pass`, `...`, or `NotImplementedError`).

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`

#### `SoftArm.setup_joint_states`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/soft_trunk.py:L138-L139`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/soft_trunk.py#L138-L139) (2 LOC)

```python
def setup_joint_states(self) -> list
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`):** Sets up default joint states for this robot part.

Implement as "return []" if this robot part does not have any important joint
states.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `list` — Returns `[]`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`

### Class `SoftTrunk`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/soft_trunk.py:L143-L425`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/soft_trunk.py#L143-L425) | **Bases:** `SemanticAnnotation` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 0 prod, 20 test

A mathematical and semantic representation of a soft continuum manipulator.

This class enables the construction of soft robotic structures that do not have
discrete rigid joints. Instead, it uses mathematical continuum models to
simulate bending and twisting behavior. Two models are supported:

Piecewise Constant Curvature (PCC): A geometric model assuming sections bend
into perfect circular arcs.

Cosserat Rod Theory: A differential model that supports internal twisting
(torsion) and stretching (extension).

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `PrefixedName` | *(required)* | The unique prefixed name assigned to this soft trunk instance. |
| `root` | `Body` | *(required)* | The base body representing the physical root of the trunk. |
| `_world` | `World` | *(required)* | Reference to the parent world containing this robot. |
| `piecewise_constant_curvature_sections` | `list[PiecewiseConstantCurvatureSection]` | `field(default_factory=list)` | The sections of a piecewise constant curvature trunk, ordered from base to tip. |
| `cosserat_sections` | `list[CosseratRodSection]` | `field(default_factory=list)` | The sections of a Cosserat rod trunk, ordered from base to tip. |
| `arms` | `list[Arm]` | `field(default_factory=list)` | List of semantic Arm structures associated with this trunk. |

#### `SoftTrunk.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/soft_trunk.py:L190-L191`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/soft_trunk.py#L190-L191) (2 LOC)

```python
def __post_init__(self)
```

**Explanation:** Delegates to `super().__post_init__()` to complete `AbstractRobot` initialization for the continuum trunk.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().__post_init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.world_description.world_entity.SemanticAnnotation.__post_init__, semantic_digital_twin.world_description.world_entity.WorldEntity.__post_init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.world_description.world_entity.SemanticAnnotation.__post_init__`, `semantic_digital_twin.world_description.world_entity.WorldEntity.__post_init__`

#### `SoftTrunk.build_piecewise_constant_curvature`

- **Kind:** `classmethod` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/soft_trunk.py:L194-L297`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/soft_trunk.py#L194-L297) (104 LOC)

```python
@classmethod
def build_piecewise_constant_curvature(cls, world: World, sections: list[SoftTrunkSection]) -> SoftTrunk
```

**Explanation:** Test-only classmethod that constructs a multi-section continuum `SoftTrunk` inside `world.modify_world()` using the Piecewise Constant Curvature (PCC) model. For each `SoftTrunkSection`, adds `kappa` (curvature) and `phi` (bending plane) degrees of freedom, chains `section.resolution` cylindrical segment bodies via PCC connections, attaches a `SoftEndEffector` and `SoftArm`, and registers the robot recursively.

**Contract (Docstring):** Builds a soft robot using the Piecewise Constant Curvature (PCC) model.

PCC is a geometric approximation that assumes soft segments deform into perfect circular arcs.

Ref: Robert J Webster III and Bryan A Jones,
    “Design and kinematic modeling of constant curvature continuum robots: A review,”
    The International Journal of Robotics Research, vol. 29, no. 13, pp. 1661-1683,
    2010.

**Parameters:**
- `world`: `World` — The world from which to create the robot view.
- `sections`: `list[SoftTrunkSection]` — A list of section configurations defining the robot's morphology.

**Returns:** `SoftTrunk` — A SoftTrunk robot view.

**Implementation Details:**
- Key calls: `world.modify_world`, `Body`, `PrefixedName`, `world.add_body`, `cls`, `DegreeOfFreedomLimits.from_position_range_and_speed`, `enumerate`, `DegreeOfFreedom`, `world.add_degree_of_freedom`, `trunk.piecewise_constant_curvature_sections.append` (+13 more)

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (6 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 6)
- Test references: `test/giskardpy_test/test_motion_statechart/test_cartesian_tasks.py:2071 (TestCartesianTasks.test_soft_trunk_cartesian_position)`, `test/semantic_digital_twin_test/test_connections/test_soft_connections.py:37 (TestSoftTrunk.test_piecewise_constant_curvature_construction)`, `test/semantic_digital_twin_test/test_connections/test_soft_connections.py:68 (TestSoftTrunk.test_piecewise_constant_curvature_kinematics)`, `test/semantic_digital_twin_test/test_connections/test_soft_connections.py:104 (TestSoftTrunk.test_soft_trunk_semantic_annotation)`, `test/semantic_digital_twin_test/test_connections/test_soft_connections.py:208 (TestSoftConnectionRebuilding.build_piecewise_constant_curvature_world)` (+1 more)

#### `SoftTrunk.build_cosserat`

- **Kind:** `classmethod` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/soft_trunk.py:L300-L425`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/soft_trunk.py#L300-L425) (126 LOC)

```python
@classmethod
def build_cosserat(cls, world: World, sections: list[SoftTrunkSection]) -> SoftTrunk
```

**Explanation:** Test-only classmethod that builds a continuum `SoftTrunk` using Cosserat Rod Theory inside `world.modify_world()`. For each section, creates four strain degrees of freedom (`bending_x`, `bending_y`, `torsion`, and `extension` initialized to `1.0`), discretizes the section into cylindrical segments connected by Cosserat connections, attaches a `SoftEndEffector` and `SoftArm`, and registers the trunk recursively.

**Contract (Docstring):** Builds a soft robot using the differential Cosserat Rod Theory.

This is a differential model that solves the robot's shape by integrating local
strain rates. Unlike PCC, it can represent axial torsion (twisting) and
longitudinal extension (stretching).

Ref: Kelan Luo, “Modeling of continuum robots: A review,”
    Journal of Physics: Conference Series, vol. 2634, pp.012029,
    Nov. 2023.

**Parameters:**
- `world`: `World` — The world from which to create the robot view.
- `sections`: `list[SoftTrunkSection]` — A list of section configurations defining the morphology.

**Returns:** `SoftTrunk` — A SoftTrunk robot view

**Implementation Details:**
- Key calls: `world.modify_world`, `Body`, `PrefixedName`, `world.add_body`, `cls`, `DegreeOfFreedomLimits.from_position_range_and_speed`, `enumerate`, `DegreeOfFreedom`, `world.add_degree_of_freedom`, `trunk.cosserat_sections.append` (+13 more)

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (4 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Test references: `test/semantic_digital_twin_test/test_connections/test_soft_connections.py:53 (TestSoftTrunk.test_cosserat_rod_construction)`, `test/semantic_digital_twin_test/test_connections/test_soft_connections.py:89 (TestSoftTrunk.test_cosserat_rod_extension)`, `test/semantic_digital_twin_test/test_connections/test_soft_connections.py:219 (TestSoftConnectionRebuilding.build_cosserat_world)`, `test/semantic_digital_twin_test/test_worlds/test_copies_keep_simulator_properties.py:426 (test_copy_keeps_soft_connection_properties)`
