[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.robots.robot_parts`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py) (1712 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 16 classes, 0 top-level functions, 97 total functions/methods (88 active, 6 test-only, 3 unreferenced)

## Overview

Core robot modeling module defining `HasRobotParts`, `AbstractRobotPart`, `RobotKinematicChain`, `Camera`, `RobotCamera`, `EndEffector`, `MobileBase`, `HasGripperActionServers`, and `AbstractRobot`, including recursive dataclass-driven part discovery, servo/drive declaration, gripper/base geometric queries, and `from_world` robot instantiation.

> **Module docstring:** The parts a robot is made of: kinematic chains, sensors, cameras, fingers and the like.

## Contents

- **Classes:** [`HasRobotParts`](#class-hasrobotparts) (4 methods), [`AbstractRobotPart`](#class-abstractrobotpart) (16 methods), [`ServoedRobotPart`](#class-servoedrobotpart) (3 methods), [`HasGripperActionServers`](#class-hasgripperactionservers) (1 methods), [`RobotKinematicChain`](#class-robotkinematicchain) (6 methods), [`Sensor`](#class-sensor) (0 methods), [`Camera`](#class-camera) (5 methods), [`RobotCamera`](#class-robotcamera) (1 methods), [`Finger`](#class-finger) (0 methods), [`EndEffector`](#class-endeffector) (11 methods), [`Torso`](#class-torso) (0 methods), [`Arm`](#class-arm) (0 methods), [`Neck`](#class-neck) (0 methods), [`MountingTable`](#class-mountingtable) (3 methods), [`MobileBase`](#class-mobilebase) (15 methods), [`AbstractRobot`](#class-abstractrobot) (32 methods)

## Classes

### Class `HasRobotParts`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L154-L269`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L154-L269) | **Bases:** `ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 2 prod, 0 test

Mixin for semantic annotations that have robot parts assigned to them.

Provides methods for robot part aggregation, as well as handling the automatic setup
of robot parts.

#### `HasRobotParts._robot_parts`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L163-L170`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L163-L170) (8 LOC)

```python
@property
def _robot_parts(self) -> list[AbstractRobotPart]
```

**Explanation:** Serves as a generic interface to access all robot parts assigned to a robot
part.

Returns a list of all robot parts assigned directly to this robot part.

**Returns:** `list[AbstractRobotPart]` — Returns `self._aggregate_robot_parts(set())`.

**Implementation Details:**
- Key calls: `self._aggregate_robot_parts`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (16 sites) (cross-pkg: 0, intra-pkg: 16, dynamic: 1, tests: 4)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:226 (HasRobotParts.setup_robot_part_semantic_annotations)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:259 (HasRobotParts._initialize_list_field)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:417 (AbstractRobotPart._setup_hardware_interfaces_for_active_connections)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:604 (RobotKinematicChain._kinematic_structure_entities)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:1409 (AbstractRobot.from_branch_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:1469 (AbstractRobot.validate)` (+10 more)
- Test references: `test/semantic_digital_twin_test/test_robots/test_input_source.py:269 (test_every_chain_of_an_annotated_robot_reads_the_world_it_stands_in)`, `test/semantic_digital_twin_test/test_robots/test_tracy_mujoco.py:79 (test_the_mounting_table_is_a_table_at_the_robots_root)`, `test/semantic_digital_twin_test/test_robots/test_world_pr2.py:763 (test_pr2_automatic_setup_correctly)`, `test/semantic_digital_twin_test/test_ros/test_robot_input_sources.py:110 (test_every_part_read_from_the_robot_is_an_input_to_apply)`

#### `HasRobotParts._aggregate_robot_parts`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L172-L200`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L172-L200) (29 LOC)

```python
def _aggregate_robot_parts(self, seen: set[UUID]) -> list[AbstractRobotPart]
```

**Explanation:** Recursively collects all `AbstractRobotPart` instances reachable from `self` by introspecting dataclass fields with `DataclassOnlyIntrospector`, traversing both direct `HasRobotParts` fields and sequence fields while using the `seen` UUID set to prevent duplicates and infinite loops.

**Contract (Docstring):** Recursively aggregates all robot parts assigned to this robot part, including
itself if it is a robot part.

Uses a set of seen UUIDs to avoid infinite recursion in case of cyclic
references and duplicates.

**Parameters:**
- `seen`: `set[UUID]`

**Returns:** `list[AbstractRobotPart]`

**Implementation Details:**
- Key calls: `introspector.discover`, `getattr`, `isinstance`, `robot_parts.extend`, `robot_part._aggregate_robot_parts`, `value._aggregate_robot_parts`, `seen.add`, `robot_parts.append`, `DataclassOnlyIntrospector`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:170 (HasRobotParts._robot_parts)`

#### `HasRobotParts.setup_robot_part_semantic_annotations`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L202-L234`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L202-L234) (33 LOC)

```python
def setup_robot_part_semantic_annotations(self) -> None
```

**Explanation:** Introspects dataclass fields of `self.__class__` via `DataclassOnlyIntrospector`: delegates sequence-typed fields to `_initialize_list_field`, and for unset concrete `AbstractRobotPart` fields not already present in `self._robot_parts`, instantiates each part via `setup_default_configuration_in_world_below_robot_root(self.root)` and recurses.

**Contract (Docstring):** Automatically discovers and initializes sub-parts by introspecting dataclass
fields.

**Returns:** `None`

**Implementation Details:**
- Key calls: `introspector.discover`, `get_origin`, `get_args`, `self._initialize_list_field`, `inspect.isclass`, `issubclass`, `inspect.isabstract`, `getattr`, `any`, `type` (+4 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Overridden by: `semantic_digital_twin.robots.robot_parts.AbstractRobot.setup_robot_part_semantic_annotations`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:1382 (AbstractRobot.setup_robot_part_semantic_annotations)`

#### `HasRobotParts._initialize_list_field`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L236-L269`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L236-L269) (34 LOC)

```python
def _initialize_list_field(self, field_name: str, types_to_initialize: list[Any])
```

**Explanation:** Ensures `field_name` holds a `list`, recursively unpacks any `Union` type arguments, and for each concrete `AbstractRobotPart` type not already in `self._robot_parts`, initializes it below `self.root`, appends it to the list, and recursively sets up its nested sub-parts.

**Contract (Docstring):** Helper to initialize all parts matching item_type and append them to a list
field.

**Parameters:**
- `field_name`: `str` — Name of the list field to initialize
- `types_to_initialize`: `list[Any]` — List of types to initialize in the field

**Implementation Details:**
- Recursive implementation.
- Key calls: `get_origin`, `self._initialize_list_field`, `get_args`, `inspect.isclass`, `issubclass`, `inspect.isabstract`, `any`, `type`, `concrete_type.setup_default_configuration_in_world_below_robot_root`, `current_list.append` (+4 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:217 (HasRobotParts.setup_robot_part_semantic_annotations)`

### Class `AbstractRobotPart`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L273-L493`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L273-L493) | **Bases:** `HasRootBody`, `HasRobotParts`, `ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 17 prod, 8 test

Abstract base class for all robot parts.

A robot part is a part of a robot that can have its own kinematic structure and
hardware interfaces, such as arms, sensors, or the mobile base. The robot property
is computed lazily to avoid circular dependencies.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `joint_states` | `list[JointState]` | `field(default_factory=list)` | Common joint states for the current robot part. |

#### `AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `abstract_classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L289-L298`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L289-L298) (10 LOC)

```python
@classmethod
@abstractmethod
def setup_default_configuration_in_world_below_robot_root(cls, robot_root: KinematicStructureEntity) -> Self
```

**Explanation:** Sets up a default configuration of this robot part in the world, below the given
robot root.

This is used to set up a default configuration of the robot part in the world
after parsing a URDF.

**Parameters:**
- `robot_root`: `KinematicStructureEntity`

**Returns:** `Self`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 1)
- Overridden by: `semantic_digital_twin.adapters.sensors.lidar.Lidar.setup_default_configuration_in_world_below_robot_root`, `semantic_digital_twin.datastructures.soft_trunk.SoftEndEffector.setup_default_configuration_in_world_below_robot_root`, `semantic_digital_twin.datastructures.soft_trunk.SoftArm.setup_default_configuration_in_world_below_robot_root`, `semantic_digital_twin.robots.armar7.Armar7LeftThumb.setup_default_configuration_in_world_below_robot_root`, `semantic_digital_twin.robots.armar7.Armar7LeftRingFinger.setup_default_configuration_in_world_below_robot_root`, `semantic_digital_twin.robots.armar7.Armar7LeftPinkyFinger.setup_default_configuration_in_world_below_robot_root`, `semantic_digital_twin.robots.armar7.Armar7LeftMiddleFinger.setup_default_configuration_in_world_below_robot_root`, `semantic_digital_twin.robots.armar7.Armar7LeftIndexFinger.setup_default_configuration_in_world_below_robot_root` (+158 more)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:229 (HasRobotParts.setup_robot_part_semantic_annotations)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:263 (HasRobotParts._initialize_list_field)`
- Test references: `test/semantic_digital_twin_test/test_robots/test_camera_annotation.py:177 (test_default_stretch_camera_uses_optical_positive_z)`

#### `AbstractRobotPart.setup_hardware_interfaces`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L301-L307`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L301-L307) (7 LOC)

```python
@abstractmethod
def setup_hardware_interfaces(self)
```

**Explanation:** Sets up a default hardware interface for this robot part by setting the
has_hardware_interface flag to True for relevant connections of this robot part.

Implement as "pass" if this robot part does not have any hardware interfaces.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `semantic_digital_twin.adapters.sensors.lidar.Lidar.setup_hardware_interfaces`, `semantic_digital_twin.datastructures.soft_trunk.SoftEndEffector.setup_hardware_interfaces`, `semantic_digital_twin.datastructures.soft_trunk.SoftArm.setup_hardware_interfaces`, `semantic_digital_twin.robots.armar7.Armar7LeftThumb.setup_hardware_interfaces`, `semantic_digital_twin.robots.armar7.Armar7LeftRingFinger.setup_hardware_interfaces`, `semantic_digital_twin.robots.armar7.Armar7LeftPinkyFinger.setup_hardware_interfaces`, `semantic_digital_twin.robots.armar7.Armar7LeftMiddleFinger.setup_hardware_interfaces`, `semantic_digital_twin.robots.armar7.Armar7LeftIndexFinger.setup_hardware_interfaces` (+157 more)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:1410 (AbstractRobot.from_branch_in_world)`

#### `AbstractRobotPart.setup_joint_states`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L310-L316`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L310-L316) (7 LOC)

```python
@abstractmethod
def setup_joint_states(self) -> list[JointState]
```

**Explanation:** Sets up default joint states for this robot part.

Implement as "return []" if this robot part does not have any important joint
states.

**Returns:** `list[JointState]`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `semantic_digital_twin.adapters.sensors.lidar.Lidar.setup_joint_states`, `semantic_digital_twin.datastructures.soft_trunk.SoftEndEffector.setup_joint_states`, `semantic_digital_twin.datastructures.soft_trunk.SoftArm.setup_joint_states`, `semantic_digital_twin.robots.armar7.Armar7LeftThumb.setup_joint_states`, `semantic_digital_twin.robots.armar7.Armar7LeftRingFinger.setup_joint_states`, `semantic_digital_twin.robots.armar7.Armar7LeftPinkyFinger.setup_joint_states`, `semantic_digital_twin.robots.armar7.Armar7LeftMiddleFinger.setup_joint_states`, `semantic_digital_twin.robots.armar7.Armar7LeftIndexFinger.setup_joint_states` (+157 more)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:1411 (AbstractRobot.from_branch_in_world)`

#### `AbstractRobotPart.add_joint_state`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L319-L324`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L319-L324) (6 LOC)

```python
@synchronized_attribute_modification
def add_joint_state(self, joint_state: JointState)
```

**Explanation:** Adds a joint state to this semantic annotation.

**Parameters:**
- `joint_state`: `JointState`

**Implementation Details:**
- Key calls: `joint_state.assign_to_robot`, `self.joint_states.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:331 (AbstractRobotPart.add_joint_states)`

#### `AbstractRobotPart.add_joint_states`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L326-L331`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L326-L331) (6 LOC)

```python
def add_joint_states(self, joint_states: list[JointState])
```

**Explanation:** Adds multiple joint states to this semantic annotation.

**Parameters:**
- `joint_states`: `list[JointState]`

**Implementation Details:**
- Key calls: `self.add_joint_state`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:1411 (AbstractRobot.from_branch_in_world)`

#### `AbstractRobotPart.get_joint_state_by_type`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L333-L343`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L333-L343) (11 LOC)

```python
def get_joint_state_by_type(self, state_type: JointStateType) -> JointState
```

**Explanation:** Scans `self.joint_states` for a `JointState` whose `state_type == state_type` and returns it, raising `NoJointStateWithType(state_type)` if none is registered.

**Contract (Docstring):** Returns a JointState for a given joint state type.

**Parameters:**
- `state_type`: `JointStateType` — The state type to search for

**Returns:** `JointState` — The joint state with the given type

**Implementation Details:**
- Key calls: `NoJointStateWithType`
- Raises: `NoJointStateWithType`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 4, dynamic: 4, tests: 55)
- Cross-package callers: `coraplex/src/coraplex/robot_plans/actions/core/robot_body.py:62 (MoveTorsoAction.create_steps)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/datastructures/robots/gripper_configuration.py:88 (GripperConfiguration.from_state_type)`, `semantic_digital_twin/src/semantic_digital_twin/robots/griplink_gripper.py:134 (GriplinkPresetConfiguration.from_state_type)`, `semantic_digital_twin/src/semantic_digital_twin/robots/griplink_gripper.py:272 (GriplinkFlexConfiguration._build_joint_state)`, `semantic_digital_twin/src/semantic_digital_twin/robots/griplink_gripper.py:273 (GriplinkFlexConfiguration._build_joint_state)`
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:331 (setup_multi_robot_apartment)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:362 (test_move_torso_multi)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:414 (test_move_gripper_multi)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:430 (test_park_arms_multi)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1461 (test_move_torso_runs_the_joint_goal_of_the_requested_state)` (+50 more)

#### `AbstractRobotPart.has_joint_state_of_type`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L345-L354`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L345-L354) (10 LOC)

```python
def has_joint_state_of_type(self, state_type: JointStateType) -> bool
```

**Explanation:** Whether this part can be commanded into the given joint state.

**Parameters:**
- `state_type`: `JointStateType` — The state type to search for

**Returns:** `bool` — True if a joint state of that type is defined

**Implementation Details:**
- Key calls: `any`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `AbstractRobotPart.create_with_new_body_in_world`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L357-L374`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L357-L374) (18 LOC)

```python
@classmethod
def create_with_new_body_in_world(cls, name: str, world: World, world_root_T_self: HomogeneousTransformationMatrix | None=None, parent_connection_specification: ConnectionSpecification | None=None, scale: Scale | None=None) -> Self
```

**Explanation:** Robot-part bodies originate from the parsed URDF, so they cannot be spawned from
scratch.

**Parameters:**
- `name`: `str` — The name of the semantic annotation.
- `world`: `World` — The world to add the annotation and body to.
- `world_root_T_self`: `HomogeneousTransformationMatrix | None` = `None` — The initial pose of the body in the world root frame.
- `parent_connection_specification`: `ConnectionSpecification | None` = `None` — Connection attaching the body to the world root. When omitted, the entity is fixed to the world root.
- `scale`: `Scale | None` = `None` — The scale used to generate the geometry of the body. When omitted, the type's default geometry scale applies.

**Returns:** `Self` — The created semantic annotation instance.

**Implementation Details:**
- Key calls: `UselessConceptError`
- Raises: `UselessConceptError` (Always, since robot-part bodies must already exist in the world.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.semantic_annotations.mixins.HasRootBody.create_with_new_body_in_world) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 17)
- Overrides: `semantic_digital_twin.semantic_annotations.mixins.HasRootBody.create_with_new_body_in_world`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_default_qualities.py:117 (test_a_new_annotation_has_the_defaults_of_its_kind)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_default_qualities.py:183 (test_the_part_of_an_apple_has_defaults_a_generic_part_does_not)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_default_qualities.py:248 (test_the_defaults_of_a_whole_and_its_parts_survive_the_database)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_default_qualities.py:245 (test_the_defaults_of_a_whole_and_its_parts_survive_the_database)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:1360 (test_add_raises_on_ambiguous_part)` (+12 more)

#### `AbstractRobotPart.get_default_root_kinematic_structure_entity_specification`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L377-L392`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L377-L392) (16 LOC)

```python
@classmethod
def get_default_root_kinematic_structure_entity_specification(cls, name: str | None=None, scale: Scale | None=None, connection_specification: ConnectionSpecification | None=None) -> BodySpecification
```

**Explanation:** Robot-part geometry comes from the parsed URDF, not from a scale, so a default
body specification cannot be derived.

**Parameters:**
- `name`: `str | None` = `None` — The name of bodies created from the specification. `None` leaves naming to the spawning annotation, which overrides it with its own name.
- `scale`: `Scale | None` = `None` — The scale used to generate the box geometry. `None` yields a geometry-less specification, matching a factory call without a scale.
- `connection_specification`: `ConnectionSpecification | None` = `None` — Connection attaching the entity to its parent. `None` defers to the annotation type's default at spawn time.

**Returns:** `BodySpecification` — A body specification with a single solid box derived from `scale`.

**Implementation Details:**
- Key calls: `UselessConceptError`
- Raises: `UselessConceptError` (Always, since robot-part bodies must already exist in the world.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.semantic_annotations.mixins.HasRootBody.get_default_root_kinematic_structure_entity_specification) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Overrides: `semantic_digital_twin.semantic_annotations.mixins.HasRootBody.get_default_root_kinematic_structure_entity_specification`, `semantic_digital_twin.semantic_annotations.mixins.HasRootKinematicStructureEntity.get_default_root_kinematic_structure_entity_specification`
- Test references: `test/semantic_digital_twin_test/test_specifications.py:1718 (test_default_spec_robot_part_raises)`, `test/semantic_digital_twin_test/test_specifications.py:1789 (test_annotation_spec_robot_part_raises)`, `test/semantic_digital_twin_test/test_specifications.py:1807 (_spawn_with_parts)`

#### `AbstractRobotPart._robot`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L395-L409`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L395-L409) (15 LOC)

```python
@property
def _robot(self) -> AbstractRobot | None
```

**Explanation:** Resolves the owning `AbstractRobot` by querying `self._world.semantic_annotations` with Entity Query Language for robots whose `_robot_parts` contains `self`. Returns `None` if unattached, raises `DuplicateRobotAssignmentsError` if claimed by multiple robots, or returns the single owner.

**Contract (Docstring):** Computes backreference to the robot this robot part belongs to.

**Returns:** `AbstractRobot | None`

**Implementation Details:**
- Key calls: `len`, `DuplicateRobotAssignmentsError`, `a(entity(robot_variable)).where(contains(robot_variable._robot_parts, self)).tolist`, `a(entity(robot_variable)).where`, `a`, `entity`, `contains`, `variable`
- Raises: `DuplicateRobotAssignmentsError`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 3, dynamic: 6, tests: 1)
- Cross-package callers: `coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:566 (GarmiCleanUpDemonstration._grasps_by_closeness)`, `coraplex/src/coraplex/robot_plans/actions/core/container.py:81 (MovesContainerByItsHandle.from_handle)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:324 (AbstractRobotPart.add_joint_state)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:1079 (MobileBase.drive)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:1139 (MobileBase._setup_servos)`
- Test references: `test/semantic_digital_twin_test/test_robots/test_world_pr2.py:702 (test_pr2_automatic_setup_correctly.verify_part)`

#### `AbstractRobotPart._setup_hardware_interfaces_for_active_connections`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L411-L421`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L411-L421) (11 LOC)

```python
def _setup_hardware_interfaces_for_active_connections(self)
```

**Explanation:** Sets up a default hardware interface for the robot part by setting the
has_hardware_interface flag to True for all active connections of all robot
parts in this robot part.

**Implementation Details:**
- Key calls: `self._world.set_dofs_has_hardware_interface`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (39 sites) (cross-pkg: 0, intra-pkg: 39, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:324 (Armar7LeftGripper.setup_hardware_interfaces)`, `semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:377 (Armar7RightGripper.setup_hardware_interfaces)`, `semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:421 (Armar7LeftArm.setup_hardware_interfaces)`, `semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:449 (Armar7RightArm.setup_hardware_interfaces)`, `semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:507 (Armar7Neck.setup_hardware_interfaces)`, `semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:531 (Armar7Torso.setup_hardware_interfaces)` (+33 more)

#### `AbstractRobotPart.active_connections`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L424-L429`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L424-L429) (6 LOC)

```python
@property
def active_connections(self) -> list[ActiveConnection]
```

**Explanation:** Property filtering `self.connections` to return only `ActiveConnection` instances belonging to this robot part.

**Returns:** `list[ActiveConnection]`

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (49 sites) (cross-pkg: 0, intra-pkg: 49, dynamic: 3, tests: 4)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/datastructures/robots/gripper_configuration.py:66 (GripperConfiguration.__post_init__)`, `semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:327 (Armar7LeftGripper.setup_joint_states)`, `semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:380 (Armar7RightGripper.setup_joint_states)`, `semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:427 (Armar7LeftArm.setup_joint_states)`, `semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:455 (Armar7RightArm.setup_joint_states)`, `semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:534 (Armar7Torso.setup_joint_states)` (+43 more)
- Test references: `test/semantic_digital_twin_test/test_robots/test_pr2_mujoco.py:154 (test_a_servo_that_states_no_dynamics_keeps_those_of_the_joint)`, `test/semantic_digital_twin_test/test_robots/test_tiago_mujoco.py:97 (test_every_joint_the_robot_moves_has_a_servo_to_move_it)`, `test/semantic_digital_twin_test/test_robots/test_tracy_mujoco.py:113 (test_every_arm_and_gripper_degree_of_freedom_is_driven_by_one_servo)`, `test/semantic_digital_twin_test/test_ros/test_robot_input_sources.py:78 (test_a_switched_chain_writes_only_its_own_joints)`

#### `AbstractRobotPart._setup_servos`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L431-L436`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L431-L436) (6 LOC)

```python
def _setup_servos(self) -> None
```

**Explanation:** Declare the servos driving this part's joints in a physical simulation (see
`_declare_servo`). Does nothing by default: such a part is moved
kinematically.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `semantic_digital_twin.robots.hsrb.HSRBMobileBase._setup_servos`, `semantic_digital_twin.robots.pr2.PR2MobileBase._setup_servos`, `semantic_digital_twin.robots.robot_parts.ServoedRobotPart._setup_servos`, `semantic_digital_twin.robots.robot_parts.MobileBase._setup_servos`, `semantic_digital_twin.robots.tiago.TiagoMujocoMobileBase._setup_servos`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:1412 (AbstractRobot.from_branch_in_world)`

#### `AbstractRobotPart._declare_servo`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L438-L466`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L438-L466) (29 LOC)

```python
def _declare_servo(self, connection: ActiveConnection1DOF, servo: JointServo) -> None
```

**Explanation:** Assigns `servo.dynamics` onto `connection.dynamics` when specified and attaches a `PositionServo` actuator named `<raw_dof>_servo` with `servo.gains` to `connection.raw_dof` via `self._add_servo` so mimic joints share their master DOF's actuator.

**Contract (Docstring):** Drive one of this part's joints with a position servo in a physical simulation:
the servo's gains become a
`semantic_digital_twin.world_description.world_entity.PositionServo`
actuator on the joint's degree of freedom, its dynamics, if it states any, the
joint's own.

A joint that follows another joint's degree of freedom, such as a gripper's
mimic joints, gets the dynamics but no actuator of its own: the servo already
driving that degree of freedom drives it too.

**Parameters:**
- `connection`: `ActiveConnection1DOF` — The joint to drive.
- `servo`: `JointServo` — What drives it.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._add_servo`, `PositionServo`, `PrefixedName`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:521 (ServoedRobotPart._setup_servos)`
- Test references: `test/semantic_digital_twin_test/test_robots/test_pr2_mujoco.py:158 (test_a_servo_that_states_no_dynamics_keeps_those_of_the_joint)`

#### `AbstractRobotPart._add_servo`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L468-L481`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L468-L481) (14 LOC)

```python
def _add_servo(self, servo: Actuator, degree_of_freedom: DegreeOfFreedom) -> None
```

**Explanation:** Drive a degree of freedom with a servo in a physical simulation, unless a servo
drives it already.

**Parameters:**
- `servo`: `Actuator` — The servo, not yet driving anything.
- `degree_of_freedom`: `DegreeOfFreedom` — The degree of freedom to drive.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._world.add_actuator`, `servo.add_dof`, `any`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:457 (AbstractRobotPart._declare_servo)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:1156 (MobileBase.declare_drive_servos)`

#### `AbstractRobotPart._compensate_gravity`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L483-L493`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L483-L493) (11 LOC)

```python
def _compensate_gravity(self) -> None
```

**Explanation:** Let a physical simulation carry the weight of this part's bodies, as a servoed
part holds its own weight.

**Returns:** `None`

**Implementation Details:**
- Key calls: `body.get_simulator_property_of_type`, `body.add_simulator_property`, `GravityCompensation`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:599 (HSRBMobileBase._setup_servos)`, `semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:688 (PR2MobileBase._setup_servos)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:523 (ServoedRobotPart._setup_servos)`, `semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:1177 (TiagoMujocoMobileBase._setup_servos)`

### Class `ServoedRobotPart`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L497-L523`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L497-L523) | **Bases:** `AbstractRobotPart`, `ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 16 prod, 2 test

A robot part whose joints are each driven by a `JointDrive` in a physical
simulation.

#### `ServoedRobotPart.drive_of_each_joint`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L505-L508`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L505-L508) (4 LOC)

```python
@property
@abstractmethod
def drive_of_each_joint(self) -> dict[str, JointDrive]
```

**Explanation:** What drives each joint of this part, by the joint's name.

**Returns:** `dict[str, JointDrive]`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Overridden by: `semantic_digital_twin.robots.hsrb.HSRBGripper.drive_of_each_joint`, `semantic_digital_twin.robots.hsrb.HSRBArm.drive_of_each_joint`, `semantic_digital_twin.robots.hsrb.HSRBNeck.drive_of_each_joint`, `semantic_digital_twin.robots.hsrb.HSRBTorso.drive_of_each_joint`, `semantic_digital_twin.robots.pr2.PR2Gripper.drive_of_each_joint`, `semantic_digital_twin.robots.pr2.PR2Neck.drive_of_each_joint`, `semantic_digital_twin.robots.pr2.PR2Arm.drive_of_each_joint`, `semantic_digital_twin.robots.pr2.PR2Torso.drive_of_each_joint` (+3 more)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:519 (ServoedRobotPart._setup_servos)`
- Test references: `test/semantic_digital_twin_test/test_robots/test_servoed_robot_parts.py:135 (test_every_position_servo_of_a_robot_is_the_drive_of_one_of_its_parts)`

#### `ServoedRobotPart.holds_its_own_weight`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L511-L516`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L511-L516) (6 LOC)

```python
@classproperty
def holds_its_own_weight(cls) -> bool
```

**Explanation:** Whether a physical simulation carries the weight of this part's bodies, see
`_compensate_gravity`.

**Returns:** `bool` — Returns `False`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.robots.robotiq_85_gripper.Robotiq85Gripper.holds_its_own_weight`, `semantic_digital_twin.robots.tiago.ServoedByItsMujocoModel.holds_its_own_weight`, `semantic_digital_twin.robots.ur10e_arm.UR10eArm.holds_its_own_weight`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:522 (ServoedRobotPart._setup_servos)`

#### `ServoedRobotPart._setup_servos`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L518-L523`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L518-L523) (6 LOC)

```python
def _setup_servos(self) -> None
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart._setup_servos`):** Declare the servos driving this part's joints in a physical simulation (see
`_declare_servo`). Does nothing by default: such a part is moved
kinematically.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._compensate_gravity`, `self.drive_of_each_joint.items`, `self._world.get_connection_by_name`, `self._declare_servo`, `drive.servo_for`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart._setup_servos`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:1412 (AbstractRobot.from_branch_in_world)`

### Class `HasGripperActionServers`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L527-L539`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L527-L539) | **Bases:** `AbstractRobotPart`, `ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 4 prod, 0 test

A gripper whose real hardware moves through ROS actions its driver serves, rather
than through commands for its joints.

#### `HasGripperActionServers.action_topic_serving`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L534-L539`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L534-L539) (6 LOC)

```python
@abstractmethod
def action_topic_serving(self, state_type: JointStateType | None) -> str | None
```

**Explanation:** Abstract method returning the ROS action topic string that executes transitions into `state_type` for a gripper, or `None` if no action server handles that state.

**Parameters:**
- `state_type`: `JointStateType | None` — The state to bring the gripper into.

**Returns:** `str | None` — The name the driver serves the action bringing the gripper into `state_type` under, None if it serves none for that state.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Overridden by: `semantic_digital_twin.robots.griplink_gripper.GriplinkGripper.action_topic_serving`, `semantic_digital_twin.robots.robotiq_85_gripper.HasParallelGripperCommandServer.action_topic_serving`
- Polymorphic/dynamic production references: `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/robotiq.py:113 (RobotiqGripperActionServerTask.create_gripper_goal)`
- Test references: `test/semantic_digital_twin_test/test_robots/test_daisy.py:54 (test_daisy_grippers_serve_each_state_under_the_topic_of_its_griplink_endpoint)`, `test/semantic_digital_twin_test/test_robots/test_daisy.py:63 (test_daisy_grippers_serve_no_state_without_a_griplink_endpoint)`

### Class `RobotKinematicChain`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L543-L644`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L543-L644) | **Bases:** `AbstractRobotPart`, `HasInputSource[JointPositionSource]`, `KinematicChain`, `ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 6 prod, 9 test

A robot part that consists of the chain of bodies and connections from its root body
to its tip body, so it can stand wherever a `KinematicChain` is taken.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `tip` | `Body` | `field(kw_only=True)` | The body at the end of the kinematic chain. |
| `source` | `TGenericInputSource` | `field(default_factory=SimulatedJointPositionSource, kw_only=True)` | Where the positions of this chain's joints come from. |

#### `RobotKinematicChain.topic_name`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L564-L568`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L564-L568) (5 LOC)

```python
@classproperty
def topic_name(cls) -> str
```

**Explanation:** The topic a robot publishes the positions of its joints on.

**Returns:** `str` — Returns `RobotTopic.JOINT_STATES`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 7)
- Overrides: `semantic_digital_twin.robots.robot_part_mixins.HasInputSource.topic_name`
- Overridden by: `semantic_digital_twin.robots.tracy.TracyLeftGripperLeftFinger.topic_name`, `semantic_digital_twin.robots.tracy.TracyLeftGripperRightFinger.topic_name`, `semantic_digital_twin.robots.tracy.TracyRightGripperLeftFinger.topic_name`, `semantic_digital_twin.robots.tracy.TracyRightGripperRightFinger.topic_name`, `semantic_digital_twin.robots.tracy.TracyLeftArm.topic_name`, `semantic_digital_twin.robots.tracy.TracyRightArm.topic_name`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:582 (RobotKinematicChain.real_source)`
- Test references: `test/semantic_digital_twin_test/test_robots/test_input_source.py:122 (PartReadFromADeclaredTopic.real_source)`, `test/semantic_digital_twin_test/test_robots/test_input_source.py:209 (test_a_switched_part_reads_the_topic_it_declares)`, `test/semantic_digital_twin_test/test_robots/test_input_source.py:225 (test_a_chain_reads_the_joint_states_every_robot_publishes)`, `test/semantic_digital_twin_test/test_robots/test_input_source.py:236 (test_a_base_lidar_whose_scanner_topic_is_unknown_declares_none)`, `test/semantic_digital_twin_test/test_ros/test_robot_input_sources.py:69 (test_a_switched_robot_reads_the_topics_its_parts_declare)` (+2 more)

#### `RobotKinematicChain.simulated_source`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L571-L572`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L571-L572) (2 LOC)

```python
@classmethod
def simulated_source(cls) -> JointPositionSource
```

**Explanation:** Implementation defined in source.

**Returns:** `JointPositionSource` — The source reading this part from the world it stands in.

**Implementation Details:**
- Key calls: `SimulatedJointPositionSource`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_part_mixins.HasInputSource.simulated_source) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_part_mixins.HasInputSource.simulated_source`

#### `RobotKinematicChain.real_source`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L574-L584`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L574-L584) (11 LOC)

```python
def real_source(self, node: Node) -> JointPositionSource
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `Node` — The ros node the messages are received on.

**Returns:** `JointPositionSource` — The source reading this part from the robot itself, on the topic this part declares.

**Implementation Details:**
- Key calls: `PendingJointPositionSource`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_part_mixins.HasInputSource.real_source) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_part_mixins.HasInputSource.real_source`

#### `RobotKinematicChain._kinematic_structure_entities`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L586-L609`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L586-L609) (24 LOC)

```python
def _kinematic_structure_entities(self, visited: set[int]) -> list[KinematicStructureEntity]
```

**Explanation:** Computes the kinematic structure entities of this kinematic chain, which are the
bodies and connections that make up the kinematic chain, including the bodies of
any robot parts that are part of this kinematic chain.

**Parameters:**
- `visited`: `set[int]` — A set of ids of semantic annotations that have already been visited in the current chain of calls.

**Returns:** `list[KinematicStructureEntity]` — A list of kinematic structure entities that are part of this semantic annotation.

**Implementation Details:**
- Key calls: `kinematic_structure_entities.extend`, `robot_part._kinematic_structure_entities`, `self._world.compute_chain_of_kinematic_structure_entities`, `visited.add`, `id`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.semantic_annotations.mixins.HasRootKinematicStructureEntity._kinematic_structure_entities`, `semantic_digital_twin.world_description.world_entity.SemanticAnnotation._kinematic_structure_entities`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:827 (SemanticAnnotation._kinematic_structure_entities._resolve_item)`

#### `RobotKinematicChain.connections`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L612-L620`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L612-L620) (9 LOC)

```python
@property
def connections(self) -> list[Connection]
```

**Explanation:** Returns the connections of the kinematic chain.

This is a list of connections between the bodies in the kinematic chain

**Returns:** `list[Connection]`

**Implementation Details:**
- Key calls: `self._world.compute_chain_of_connections`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Overrides: `semantic_digital_twin.semantic_annotations.mixins.HasRootKinematicStructureEntity.connections`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:632 (RobotKinematicChain.approximate_length)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_robot_input_sources.py:77 (test_a_switched_chain_writes_only_its_own_joints)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_semantic_annotations.py:394 (test_minimal_robot_annotation)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_semantic_annotations.py:445 (test_kinematic_chain_with_root_equal_tip_has_no_connections)`

#### `RobotKinematicChain.approximate_length`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L622-L644`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L622-L644) (23 LOC)

```python
def approximate_length(self) -> float
```

**Explanation:** Estimates the chain's reach by summing Euclidean distances between consecutive `connection.parent.global_pose` and `connection.child.global_pose` along `self.connections`, substituting `connection.dof.limits.upper.position` for prismatic `ScrewAxisConnection` joints to capture maximum extension.

**Contract (Docstring):** Approximates the length of the kinematic chain by adding up  the distance
between each body pair along the chain. For a `ScrewAxisConnection` that
`ScrewAxisConnection.behaves_like_a_prismatic_connection`, the upper
limit of the connection is used, so the function returns the maximum length.

**Returns:** `float` — the approximate length of the kinematic chain

**Implementation Details:**
- Key calls: `isinstance`, `parent_pose.position.euclidean_distance`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 0, dynamic: 0, tests: 9)
- Cross-package callers: `coraplex/src/coraplex/locations/costmaps.py:854 (RingCostmap.from_arm_reach_distance)`, `coraplex/src/coraplex/locations/locations.py:147 (ReachabilityLocation.candidates)`
- Test references: `test/coraplex_test/test_designator/test_multi_robot_location_designator.py:162 (test_new_reachability_location_body)`, `test/coraplex_test/test_grasp_choice.py:82 (test_pick_up_keeps_its_grasp_even_when_it_cannot_be_reached)`, `test/coraplex_test/test_locations.py:179 (test_a_ring_from_the_arm_reach_distance_stands_off_by_the_reach_fraction)`, `test/coraplex_test/test_locations.py:270 (test_a_reachability_location_offers_no_standing_pose_farther_than_the_arm_is_long)`, `test/coraplex_test/test_locations.py:277 (test_a_reachability_location_offers_no_standing_pose_farther_than_the_arm_is_long)` (+4 more)

### Class `Sensor`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L648-L651`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L648-L651) | **Bases:** `HasRootBody`, `ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 5 prod, 5 test

A sensor rooted at the body from which it perceives the environment.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Camera`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L662-L724`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L662-L724) | **Bases:** `Sensor`, `Generic[TCameraModel]`, `SubClassSafeGeneric` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 39 prod, 50 test

An image sensor rooted at its optical frame.

The root axes are positive x right, positive y down, and positive z into the scene.
Its mounting pose belongs to the world connection of the root body.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `camera_model` | `TCameraModel` | `field(kw_only=True)` | Native projection model of the camera. |
| `camera_range` | `CameraRange` | `field(default_factory=CameraRange, kw_only=True)` | Usable distance interval of the camera. |
| `modalities` | `tuple[CameraModality, ...]` | `field(default_factory=tuple, kw_only=True)` | Kinds of image data the camera can produce. |

#### `Camera.field_of_view`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L686-L690`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L686-L690) (5 LOC)

```python
@property
def field_of_view(self) -> FieldOfView
```

**Explanation:** Return the angular extent of the native camera model.

**Returns:** `FieldOfView` — Returns `self.camera_model.field_of_view`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 1, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py:230 (get_visible_bodies)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py:323 (occluding_bodies)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py:335 (occluding_bodies)`
- Test references: `test/robokudo_test/test_ray_tracing_camera_interface.py:106 (test_interface_publishes_effective_model_for_field_of_view_camera)`, `test/semantic_digital_twin_test/test_robots/test_camera_annotation.py:67 (test_camera_can_be_added_without_a_robot)`

#### `Camera.resolution`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L693-L697`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L693-L697) (5 LOC)

```python
@property
def resolution(self) -> CameraResolution
```

**Explanation:** Return the native image resolution.

**Returns:** `CameraResolution` — Returns `self.camera_model.resolution`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 3, tests: 19)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py:228 (get_visible_bodies)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py:321 (occluding_bodies)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py:333 (occluding_bodies)`
- Test references: `test/robokudo_test/test_yolo/_black_wall_scene.py:67 (BlackWallScene.color_image)`, `test/robokudo_test/test_yolo/_black_wall_scene.py:85 (BlackWallScene.place_in_pipeline)`, `test/robokudo_test/test_yolo/_black_wall_scene.py:105 (BlackWallScene.place_in_pipeline)`, `test/semantic_digital_twin_test/test_raytracer/test_camera_orientation.py:144 (test_render_places_top_left_optical_ray_at_top_left_pixel)`, `test/semantic_digital_twin_test/test_raytracer/test_camera_rendering.py:138 (test_combined_render_uses_requested_depth_convention)` (+14 more)

#### `Camera.viewing_direction`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L700-L706`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L700-L706) (7 LOC)

```python
@property
def viewing_direction(self) -> Vector3
```

**Explanation:** Property returning the unit optical forward axis `Vector3.Z(reference_frame=self.root)` expressed in the camera's optical root frame.

**Contract (Docstring):** Return optical positive z expressed in the camera root.

**Returns:** `Vector3` — Forward direction with the optical root as its reference frame.

**Implementation Details:**
- Key calls: `Vector3.Z`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 15)
- Cross-package callers: `coraplex/src/coraplex/robot_plans/actions/core/navigation.py:108 (LookAtAction.create_steps)`
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1570 (test_look_at_points_along_the_optical_viewing_direction)`, `test/coraplex_test/test_transporting.py:1132 (test_facing_and_looking_at_a_target_turns_the_base_and_the_camera_towards_it)`, `test/robokudo_test/test_camera_replay.py:216 (test_full_snapshot_replays_only_camera_context)`, `test/robokudo_test/test_camera_replay.py:215 (test_full_snapshot_replays_only_camera_context)`, `test/semantic_digital_twin_test/test_raytracer/test_camera_orientation.py:61 (test_viewing_direction_uses_optical_root)` (+10 more)

#### `Camera.optical_R_forward_view`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L709-L715`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L709-L715) (7 LOC)

```python
@classproperty
def optical_R_forward_view(cls: type[Camera]) -> HomogeneousTransformationMatrix
```

**Explanation:** Express the x-forward viewing frame in right-down-forward optical axes.

**Returns:** `HomogeneousTransformationMatrix` — Rotation from the forward-view frame into optical axes.

**Implementation Details:**
- Key calls: `HomogeneousTransformationMatrix.from_xyz_rpy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:724 (Camera.world_T_forward_view)`, `semantic_digital_twin/src/semantic_digital_twin/spatial_computations/raytracer.py:456 (RayTracer.render)`
- Test references: `test/semantic_digital_twin_test/test_raytracer/test_camera_orientation.py:182 (test_forward_view_preserves_optical_root_orientation_under_robot_motion)`, `test/semantic_digital_twin_test/test_raytracer/test_camera_rendering.py:123 (camera_intersections)`

#### `Camera.world_T_forward_view`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L718-L724`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L718-L724) (7 LOC)

```python
@property
def world_T_forward_view(self) -> HomogeneousTransformationMatrix
```

**Explanation:** Return the world-space x-forward pose with the optical image orientation.

**Returns:** `HomogeneousTransformationMatrix` — Forward-view pose preserving the optical root orientation.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 7)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py:227 (get_visible_bodies)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py:297 (occluding_bodies)`
- Test references: `test/semantic_digital_twin_test/test_raytracer/test_camera_orientation.py:181 (test_forward_view_preserves_optical_root_orientation_under_robot_motion)`, `test/semantic_digital_twin_test/test_raytracer/test_camera_rendering.py:121 (camera_intersections)`, `test/semantic_digital_twin_test/test_raytracer/test_camera_rendering.py:137 (test_combined_render_uses_requested_depth_convention)`, `test/semantic_digital_twin_test/test_raytracer/test_camera_rendering.py:177 (test_combined_render_handles_no_hits)`, `test/semantic_digital_twin_test/test_raytracer/test_camera_rendering.py:373 (test_combined_render_uses_same_first_hit_for_depth_and_segmentation)` (+2 more)

### Class `RobotCamera`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L734-L786`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L734-L786) | **Bases:** `Camera[TCameraModel]`, `AbstractRobotPart`, `Generic[TCameraModel]`, `ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 34 prod, 17 test

An optical-frame-rooted camera that participates in robot-part lifecycle handling.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `default_camera` | `bool` | `False` | Whether this camera is the robot's default camera. |
| `minimal_height` | `float` | `0.0` | Minimal camera height above the ground in meters. |
| `maximal_height` | `float` | `1.0` | Maximal camera height above the ground in meters. |

#### `RobotCamera.create_optical_body`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L755-L786`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L755-L786) (32 LOC)

```python
@staticmethod
def create_optical_body(mounting_body: Body, parent_T_optical: HomogeneousTransformationMatrix) -> Body
```

**Explanation:** Static helper that creates a geometry-free optical frame `Body` (`<mounting_body>_camera_optical_frame`) and attaches it to `mounting_body` inside `world.modify_world()` via a `FixedConnection` using `parent_T_optical`.

**Contract (Docstring):** Add a geometry-free optical body when the robot description lacks an optical frame.

Use the returned body as the camera root. If the description already provides
an optical frame, use that body directly as the camera root instead.

**Parameters:**
- `mounting_body`: `Body` — Mounting body in the robot world.
- `parent_T_optical`: `HomogeneousTransformationMatrix` — Optical pose relative to the mounting body.

**Returns:** `Body` — Optical body attached by a fixed connection.

**Implementation Details:**
- Key calls: `mounting_body._world.modify_world`, `mounting_body._world.add_connection`, `FixedConnection`, `HomogeneousTransformationMatrix`, `Body`, `PrefixedName`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (7 sites) (cross-pkg: 0, intra-pkg: 7, dynamic: 0, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/armar7.py:481 (AzureKinectRGB.setup_default_configuration_in_world_below_robot_root)`, `semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py:439 (DAiSyCamera.setup_default_configuration_in_world_below_robot_root)`, `semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:202 (GarmiCamera.setup_default_configuration_in_world_below_robot_root)`, `semantic_digital_twin/src/semantic_digital_twin/robots/icub3.py:569 (ICub3Camera.setup_default_configuration_in_world_below_robot_root)`, `semantic_digital_twin/src/semantic_digital_twin/robots/justin.py:435 (JustinCamera.setup_default_configuration_in_world_below_robot_root)`, `semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:1058 (TiagoMujocoCamera.setup_default_configuration_in_world_below_robot_root)` (+1 more)
- Test references: `test/semantic_digital_twin_test/test_robots/test_optical_camera_roots.py:61 (test_optical_root_preserves_mounting_pose)`, `test/semantic_digital_twin_test/test_robots/test_optical_camera_roots.py:114 (test_optical_mount_follows_parent_motion)`

### Class `Finger`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L790-L800`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L790-L800) | **Bases:** `RobotKinematicChain`, `ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 50 prod, 0 test

A finger is a kinematic chain attached to a gripper to manipulate objects.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `finger_tip_frame` | `Body \| None` | `None` | The frame of the finger tip.  Could be used to align the finger with, for example, a button. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `EndEffector`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L804-L973`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L804-L973) | **Bases:** `AbstractRobotPart`, `ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 50 prod, 42 test

Abstract base class of robot end effector.

Always has a tool frame.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `tool_frame` | `Body` | `field(kw_only=True)` | The tool frame or tool center point of the end_effector.  Usually the point the robot tries to align with the object. |

#### `EndEffector.default_configuration`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L818-L834`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L818-L834) (17 LOC)

```python
def default_configuration(self, state_type: GripperState, finger_velocity: float | None=None) -> GripperConfiguration
```

**Explanation:** Builds a `GripperStateConfiguration` from `state_type` via `GripperStateConfiguration.from_state_type(self, state_type)` and sets `configuration.finger_velocity` when supplied.

**Contract (Docstring):** Build the default gripper configuration for a state this end effector declares.

**Parameters:**
- `state_type`: `GripperState` — The state type to build the configuration for.
- `finger_velocity`: `float | None` = `None` — Optional maximum finger joint velocity (in m/s) to enforce during the motion.

**Returns:** `GripperConfiguration` — The configuration carrying the declared joint state for that type.

**Implementation Details:**
- Key calls: `GripperStateConfiguration.from_state_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 15, tests: 28)
- Overridden by: `semantic_digital_twin.robots.griplink_gripper.GriplinkGripper.default_configuration`
- Cross-package callers: `coraplex/demos/coraplex_failure_handling_demo/demo.py:320 (OpenGripperBeforeReading.nodes_to_insert)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/griplink_gripper.py:335 (GriplinkGripper.default_configuration)`
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:404 (test_move_gripper_multi)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1473 (test_set_gripper_drives_the_gripper_it_names)`, `test/coraplex_test/test_designator/test_multi_stationary_robot_action_designator.py:250 (test_move_gripper_multi)`, `test/coraplex_test/test_designator/test_multi_stationary_robot_action_designator.py:264 (test_move_gripper_multi)`, `test/coraplex_test/test_plan/test_failure_diagnosis.py:112 (gripper_open_check)` (+23 more)

#### `EndEffector.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L836-L841`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L836-L841) (6 LOC)

```python
def __post_init__(self)
```

**Explanation:** Calls `super().__post_init__()` and verifies that `self.approach_axis` and `self.closing_axis` are orthogonal (`abs(approach @ closing) <= 1e-6`), raising `GripperAxesNotPerpendicular` otherwise.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `np.isclose`, `float`, `GripperAxesNotPerpendicular`, `self.closing_axis.to_np`, `self.approach_axis.to_np`, `super().__post_init__`, `super`
- Raises: `GripperAxesNotPerpendicular`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.world_description.world_entity.SemanticAnnotation.__post_init__, semantic_digital_twin.world_description.world_entity.WorldEntity.__post_init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.world_description.world_entity.SemanticAnnotation.__post_init__`, `semantic_digital_twin.world_description.world_entity.WorldEntity.__post_init__`

#### `EndEffector.approach_axis`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L845-L853`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L845-L853) (9 LOC)

```python
@property
@abstractmethod
def approach_axis(self) -> Vector3
```

**Explanation:** The direction the gripper travels toward an object, expressed in
`tool_frame`.

It is the x-axis of the grasp frame
`semantic_digital_twin.semantic_annotations.mixins.IsGraspable.grasp_candidates`
describes.

**Returns:** `Vector3`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 6)
- Overridden by: `semantic_digital_twin.datastructures.soft_trunk.SoftEndEffector.approach_axis`, `semantic_digital_twin.robots.armar7.Armar7LeftGripper.approach_axis`, `semantic_digital_twin.robots.armar7.Armar7RightGripper.approach_axis`, `semantic_digital_twin.robots.daisy.DAiSyLeftGripper.approach_axis`, `semantic_digital_twin.robots.daisy.DAiSyRightGripper.approach_axis`, `semantic_digital_twin.robots.garmi.GarmiLeftGripper.approach_axis`, `semantic_digital_twin.robots.garmi.GarmiRightGripper.approach_axis`, `semantic_digital_twin.robots.hsrb.HSRBGripper.approach_axis` (+15 more)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/exceptions.py:2533 (GripperAxesNotPerpendicular.error_message)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:838 (EndEffector.__post_init__)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:873 (EndEffector.tool_R_grasp)`
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:509 (test_follow_tcp_path_multi)`, `test/semantic_digital_twin_test/test_robots/test_end_effector_grasps.py:163 (test_the_approach_axis_is_the_grasp_frames_x_axis)`, `test/semantic_digital_twin_test/test_robots/test_end_effector_grasps.py:188 (test_the_approach_axis_follows_the_grippers_own_convention)`, `test/semantic_digital_twin_test/test_robots/test_end_effector_grasps.py:191 (test_the_approach_axis_follows_the_grippers_own_convention)`, `test/semantic_digital_twin_test/test_robots/test_end_effector_grasps.py:213 (test_every_robot_states_its_axes_in_the_frame_they_belong_to)` (+1 more)

#### `EndEffector.closing_axis`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L857-L864`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L857-L864) (8 LOC)

```python
@property
@abstractmethod
def closing_axis(self) -> Vector3
```

**Explanation:** The axis the fingers close along, expressed in `tool_frame`.

It is the y-axis of the grasp frame
`semantic_digital_twin.semantic_annotations.mixins.IsGraspable.grasp_candidates`
describes, and has to be perpendicular to `approach_axis`.

**Returns:** `Vector3`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 2)
- Overridden by: `semantic_digital_twin.datastructures.soft_trunk.SoftEndEffector.closing_axis`, `semantic_digital_twin.robots.armar7.Armar7LeftGripper.closing_axis`, `semantic_digital_twin.robots.armar7.Armar7RightGripper.closing_axis`, `semantic_digital_twin.robots.daisy.DAiSyLeftGripper.closing_axis`, `semantic_digital_twin.robots.daisy.DAiSyRightGripper.closing_axis`, `semantic_digital_twin.robots.garmi.GarmiLeftGripper.closing_axis`, `semantic_digital_twin.robots.garmi.GarmiRightGripper.closing_axis`, `semantic_digital_twin.robots.hsrb.HSRBGripper.closing_axis` (+15 more)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/exceptions.py:2534 (GripperAxesNotPerpendicular.error_message)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:839 (EndEffector.__post_init__)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:874 (EndEffector.tool_R_grasp)`
- Test references: `test/semantic_digital_twin_test/test_robots/test_end_effector_grasps.py:171 (test_the_closing_axis_is_the_grasp_frames_y_axis)`, `test/semantic_digital_twin_test/test_robots/test_end_effector_grasps.py:214 (test_every_robot_states_its_axes_in_the_frame_they_belong_to)`

#### `EndEffector.tool_R_grasp`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L867-L876`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L867-L876) (10 LOC)

```python
@property
def tool_R_grasp(self) -> RotationMatrix
```

**Explanation:** The grasp frame's orientation in `tool_frame`, spanned by
`approach_axis` and `closing_axis`.

**Returns:** `RotationMatrix` — Returns `RotationMatrix.from_vectors(x=self.approach_axis, y=self.closing_axis, reference_frame=self.tool_frame)`.

**Implementation Details:**
- Key calls: `RotationMatrix.from_vectors`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 5)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:888 (EndEffector.tool_frame_goal)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:955 (EndEffector.body_T_grasp)`
- Test references: `test/giskardpy_test/test_motion_statechart/test_cartesian_tasks.py:1313 (TestCartesianTasks.test_grasp_frame_orientation)`, `test/semantic_digital_twin_test/test_robots/test_end_effector_grasps.py:162 (test_the_approach_axis_is_the_grasp_frames_x_axis)`, `test/semantic_digital_twin_test/test_robots/test_end_effector_grasps.py:170 (test_the_closing_axis_is_the_grasp_frames_y_axis)`, `test/semantic_digital_twin_test/test_robots/test_end_effector_grasps.py:241 (test_tool_frame_goal_applies_the_end_effectors_own_orientation)`, `test/semantic_digital_twin_test/test_robots/test_end_effector_grasps.py:285 (test_the_held_grasp_is_turned_the_way_the_gripper_faces)`

#### `EndEffector.tool_frame_goal`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L878-L893`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L878-L893) (16 LOC)

```python
def tool_frame_goal(self, grasp_pose: Pose) -> Pose
```

**Explanation:** Express a grasp frame as a goal for this end effector's tool frame.

Grippers differ in which way their tool frame points, so a grasp frame only
becomes a tool frame goal once the end effector's own orientation is applied.

**Parameters:**
- `grasp_pose`: `Pose` — The grasp frame to reach.

**Returns:** `Pose` — The pose the tool frame has to reach, in `grasp_pose`'s frame.

**Implementation Details:**
- Key calls: `Pose`, `self.tool_R_grasp.inverse`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 5)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:904 (EndEffector.tool_frame_goal_for_point)`
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:477 (test_reach_action_multi)`, `test/coraplex_test/test_designator/test_multi_stationary_robot_action_designator.py:235 (test_reach_action_multi)`, `test/semantic_digital_twin_test/test_robots/test_end_effector_grasps.py:225 (test_tool_frame_goal_keeps_the_grasp_position)`, `test/semantic_digital_twin_test/test_robots/test_end_effector_grasps.py:239 (test_tool_frame_goal_applies_the_end_effectors_own_orientation)`, `test/semantic_digital_twin_test/test_robots/test_end_effector_grasps.py:436 (test_the_goal_for_a_grasp_turns_the_gripper_the_same_way_as_the_tool_frame_goal)`

#### `EndEffector.tool_frame_goal_for_point`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L895-L910`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L895-L910) (16 LOC)

```python
def tool_frame_goal_for_point(self, tool_P_point: Point3, grasp_pose: Pose) -> Pose
```

**Explanation:** Express a grasp frame as the goal that puts a point of this gripper on it, where
`tool_frame_goal` puts the tool frame itself there.

**Parameters:**
- `tool_P_point`: `Point3` — The point to put on the grasp, read in the tool frame.
- `grasp_pose`: `Pose` — The grasp frame to reach.

**Returns:** `Pose` — The pose the tool frame has to reach, in `grasp_pose`'s frame.

**Implementation Details:**
- Key calls: `Pose`, `self.tool_frame_goal`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:474 (HasTwoFingers.tool_frame_goal_for_grasp)`

#### `EndEffector.held_body`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L913-L926`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L913-L926) (14 LOC)

```python
@property
def held_body(self) -> Body | None
```

**Explanation:** Inspects `self.tool_frame.child_kinematic_structure_entities`, returning `None` if empty, the single held `Body` if one child is attached, or raising `MoreThanOneBodyHeld` if multiple bodies are attached to `tool_frame`.

**Contract (Docstring):** The body hanging off the tool frame.

**Returns:** `Body | None` — The held body, or `None` when the gripper holds nothing.

**Implementation Details:**
- Key calls: `len`, `MoreThanOneBodyHeld`
- Raises: `MoreThanOneBodyHeld` (If the tool frame has more than one child, since there is then no single body the gripper holds.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 3)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/align_planes.py:176 (KeepHeldBodyUpright.on_start)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:938 (EndEffector.held_body_T_grasp_at)`
- Test references: `test/semantic_digital_twin_test/test_robots/test_end_effector_grasps.py:251 (test_an_empty_gripper_holds_nothing)`, `test/semantic_digital_twin_test/test_robots/test_end_effector_grasps.py:257 (test_the_held_body_is_the_one_below_the_tool_frame)`, `test/semantic_digital_twin_test/test_robots/test_end_effector_grasps.py:268 (test_a_gripper_with_two_bodies_attached_holds_no_single_one)`

#### `EndEffector.held_body_T_grasp_at`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L928-L941`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L928-L941) (14 LOC)

```python
def held_body_T_grasp_at(self, tool_P_point: Point3) -> Pose
```

**Explanation:** The grasp this gripper has on the body it holds, read off the transform between
the tool frame and that body, with the grasp sitting at a given point of the
gripper rather than at the tool frame.

**Parameters:**
- `tool_P_point`: `Point3` — The point the grasp sits at, read in the tool frame.

**Returns:** `Pose` — The grasp frame, in `held_body`'s frame.

**Implementation Details:**
- Key calls: `self.body_T_grasp`, `NothingHeld`
- Raises: `NothingHeld` (If the gripper holds nothing.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_part_mixins.py:484 (HasTwoFingers.held_body_T_grasp)`
- Test references: `test/semantic_digital_twin_test/test_robots/test_end_effector_grasps.py:318 (test_the_held_grasp_can_be_read_at_any_point_of_the_gripper)`

#### `EndEffector.body_T_grasp`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L943-L957`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L943-L957) (15 LOC)

```python
def body_T_grasp(self, *, body: Body, tool_P_grasp: Point3) -> Pose
```

**Explanation:** The grasp this gripper has on `body` as both stand now, whether or not `body`
hangs off the tool frame.

**Parameters:**
- `body`: `Body` — The body the grasp is on.
- `tool_P_grasp`: `Point3` — The point of the gripper the grasp sits at.

**Returns:** `Pose` — The grasp frame, in the frame of `body`.

**Implementation Details:**
- Key calls: `HomogeneousTransformationMatrix.from_point_rotation_matrix`, `self._world.transform`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 3)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:941 (EndEffector.held_body_T_grasp_at)`
- Test references: `test/semantic_digital_twin_test/test_robots/test_end_effector_grasps.py:350 (test_the_grasp_on_a_body_not_below_the_tool_frame_is_read_the_same)`, `test/semantic_digital_twin_test/test_robots/test_end_effector_grasps.py:349 (test_the_grasp_on_a_body_not_below_the_tool_frame_is_read_the_same)`, `test/semantic_digital_twin_test/test_robots/test_end_effector_grasps.py:354 (test_the_grasp_on_a_body_not_below_the_tool_frame_is_read_the_same)`

#### `EndEffector.held_bodies`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L960-L973`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L960-L973) (14 LOC)

```python
@property
def held_bodies(self) -> list[Body]
```

**Explanation:** Read-only property returning `[entity for entity in self._world.get_kinematic_structure_entities_of_branch(self.tool_frame) if entity != self.tool_frame and isinstance(entity, Body) and entity.has_collision()]`.

**Returns:** `list[Body]` — The bodies with collision attached below the tool frame, where a grasped object hangs after a pick-up.

**Implementation Details:**
- Key calls: `self._world.get_kinematic_structure_entities_of_branch`, `isinstance`, `entity.has_collision`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:357 (AllowCollisionBetweenEndEffectorsAndHeldBodies._update)`, `semantic_digital_twin/src/semantic_digital_twin/exceptions.py:2562 (MoreThanOneBodyHeld.error_message)`

### Class `Torso`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L977-L981`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L977-L981) | **Bases:** `RobotKinematicChain`, `ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 25 prod, 0 test

The torso of a robot, which is a kinematic chain providing additional shared degrees
of freedom to its attachments, such as arms or the neck.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Arm`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L985-L988`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L985-L988) | **Bases:** `RobotKinematicChain`, `HasEndEffector[TGenericEndEffector]`, `ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 50 prod, 19 test

An arm is a kinematic chain that has an end effector attached to it.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Neck`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L992-L999`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L992-L999) | **Bases:** `RobotKinematicChain`, `HasSensors[Unpack[TGenericSensors]]`, `ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 19 prod, 0 test

The neck of a robot, which is a kinematic chain that has a camera attached to it.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MountingTable`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L1006-L1023`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L1006-L1023) | **Bases:** `Table`, `AbstractRobotPart`, `ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 2 prod, 0 test

The table a stationary robot is bolted onto: the robot's base and, at the same
time, a table objects can stand on, with everything the `Table` annotation
offers such as its supporting surface.

#### `MountingTable.setup_hardware_interfaces`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L1013-L1014`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L1013-L1014) (2 LOC)

```python
def setup_hardware_interfaces(self)
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`):** Sets up a default hardware interface for this robot part by setting the
has_hardware_interface flag to True for relevant connections of this robot part.

Implement as "pass" if this robot part does not have any hardware interfaces.

No-op / placeholder implementation (`pass`, `...`, or `NotImplementedError`).

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_hardware_interfaces`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:1410 (AbstractRobot.from_branch_in_world)`

#### `MountingTable.setup_joint_states`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L1016-L1017`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L1016-L1017) (2 LOC)

```python
def setup_joint_states(self) -> list[JointState]
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`):** Sets up default joint states for this robot part.

Implement as "return []" if this robot part does not have any important joint
states.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `list[JointState]` — Returns `[]`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_joint_states`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:1411 (AbstractRobot.from_branch_in_world)`

#### `MountingTable.setup_default_configuration_in_world_below_robot_root`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L1020-L1023`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L1020-L1023) (4 LOC)

```python
@classmethod
def setup_default_configuration_in_world_below_robot_root(cls, robot_root: KinematicStructureEntity) -> Self
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`):** Sets up a default configuration of this robot part in the world, below the given
robot root.

This is used to set up a default configuration of the robot part in the world
after parsing a URDF.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `robot_root`: `KinematicStructureEntity`

**Returns:** `Self` — Returns `cls(root=robot_root)`.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.setup_default_configuration_in_world_below_robot_root`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:229 (HasRobotParts.setup_robot_part_semantic_annotations)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:263 (HasRobotParts._initialize_list_field)`

### Class `MobileBase`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L1027-L1218`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L1027-L1218) | **Bases:** `AbstractRobotPart`, `Generic[TGenericDrive]`, `HasInputSource[BasePoseSource]`, `ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 24 prod, 33 test

The base of a robot.

The drive connection attaching the base to its `odom` frame is bound as the
generic parameter (e.g. `MobileBase[OmniDrive]`) by each concrete mobile base.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `full_body_controlled` | `bool` | `field(default=False, kw_only=True)` | If True, the robot can move its entire body during a motion.  If False, only the robot will always stand still when moving an arm. |
| `source` | `TGenericInputSource` | `field(default_factory=SimulatedBasePoseSource, kw_only=True)` | Where the pose of this base comes from. |

#### `MobileBase.simulated_source`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L1052-L1053`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L1052-L1053) (2 LOC)

```python
@classmethod
def simulated_source(cls) -> BasePoseSource
```

**Explanation:** Implementation defined in source.

**Returns:** `BasePoseSource` — The source reading this part from the world it stands in.

**Implementation Details:**
- Key calls: `SimulatedBasePoseSource`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_part_mixins.HasInputSource.simulated_source) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_part_mixins.HasInputSource.simulated_source`

#### `MobileBase.real_source`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L1055-L1069`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L1055-L1069) (15 LOC)

```python
def real_source(self, node: Node) -> BasePoseSource
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `Node` — The ros node the messages are received on.

**Returns:** `BasePoseSource` — The source reading this part from the robot itself, on the topic this part declares.

**Implementation Details:**
- Key calls: `SubscribedBasePoseSource`
- Raises: `MissingDriveConnectionError` (If there is no drive the odometry could be written into.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_part_mixins.HasInputSource.real_source) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_part_mixins.HasInputSource.real_source`

#### `MobileBase.drive`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L1072-L1082`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L1072-L1082) (11 LOC)

```python
@property
def drive(self) -> WheeledDrive
```

**Explanation:** Property returning `self._robot.drive` (`WheeledDrive`), raising `MissingDriveConnectionError` if the mobile base is not attached to a robot or the robot has no drive connection.

**Contract (Docstring):** The drive attaching the root of this base's robot to its parent.

**Returns:** `WheeledDrive`

**Implementation Details:**
- Key calls: `MissingDriveConnectionError`
- Raises: `MissingDriveConnectionError` (If this base belongs to no robot, or its robot is not attached by a drive.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 1, tests: 16)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:339 (DrivenBaseGoal.driven_body)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:1068 (MobileBase.real_source)`
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1758 (robot_without_differential_drive_context)`, `test/semantic_digital_twin_test/test_robots/test_drive_connection_type.py:33 (test_a_mobile_base_is_moved_by_the_drive_of_its_robot)`, `test/semantic_digital_twin_test/test_robots/test_drive_connection_type.py:43 (test_a_mobile_base_of_a_robot_attached_without_a_drive_has_no_drive)`, `test/semantic_digital_twin_test/test_robots/test_hsr_mujoco.py:131 (test_every_commanded_joint_the_hand_and_the_drive_are_driven_by_one_servo)`, `test/semantic_digital_twin_test/test_robots/test_hsr_mujoco.py:166 (test_the_drive_servos_have_the_gains_the_base_declares)` (+11 more)

#### `MobileBase.forward_axis`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L1086-L1089`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L1086-L1089) (4 LOC)

```python
@classproperty
@abstractmethod
def forward_axis(cls) -> Vector3
```

**Explanation:** The axis of this base that points where the robot faces.

**Returns:** `Vector3`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.robots.armar7.Armar7MobileBase.forward_axis`, `semantic_digital_twin.robots.garmi.GarmiMobileBase.forward_axis`, `semantic_digital_twin.robots.hsrb.HSRBMobileBase.forward_axis`, `semantic_digital_twin.robots.icub3.ICub3MobileBase.forward_axis`, `semantic_digital_twin.robots.justin.JustinMobileBase.forward_axis`, `semantic_digital_twin.robots.mmp_dresden.MMPDresdenMobileBase.forward_axis`, `semantic_digital_twin.robots.pr2.PR2MobileBase.forward_axis`, `semantic_digital_twin.robots.stretch.StretchMobileBase.forward_axis` (+3 more)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:1179 (MobileBase.base_R_front)`

#### `MobileBase.drive_servos`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L1092-L1097`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L1092-L1097) (6 LOC)

```python
@property
def drive_servos(self) -> DriveServos | None
```

**Explanation:** The servos moving this base across the floor in a physical simulation, or
`None` if the base is moved kinematically there.

**Returns:** `DriveServos | None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.robots.hsrb.HSRBMobileBase.drive_servos`, `semantic_digital_twin.robots.pr2.PR2MobileBase.drive_servos`, `semantic_digital_twin.robots.tiago.TiagoMujocoMobileBase.drive_servos`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:1152 (MobileBase.declare_drive_servos)`

#### `MobileBase.odometry_body_name`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L1100-L1105`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L1100-L1105) (6 LOC)

```python
@classproperty
def odometry_body_name(cls) -> str
```

**Explanation:** Classproperty returning the default odometry reference body name `"odom"`, overridden by robots such as `PR2MobileBase` that use a different frame.

**Contract (Docstring):** The name of the frame the real robot reports the odometry of this base relative
to.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (4 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 5, tests: 2)
- Overridden by: `semantic_digital_twin.robots.pr2.PR2MobileBase.odometry_body_name`
- Polymorphic/dynamic production references: `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/hsr/configs.py:23 (HSRVelocityInterface.setup)`, `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/stretch/configs.py:44 (StretchVelocityInterface.setup)`, `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/tiago/configs.py:87 (TiagoVelocityInterface.setup)`, `giskardpy/src/giskardpy/middleware/ros2/scripts/other_robots/garmi/configs.py:46 (GarmiVelocityInterface.setup)`, `semantic_digital_twin/src/semantic_digital_twin/specifications/robots.py:233 (RobotSpecification._odometry_body_name)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_stretch_configs.py:92 (test_velocity_interface_reads_the_localization_relative_to_the_odometry_frame_of_its_mobile_base)`, `test/semantic_digital_twin_test/test_specifications.py:657 (_odometry_bodies)`

#### `MobileBase.drive_velocity_limits`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L1108-L1112`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L1108-L1112) (5 LOC)

```python
@classproperty
def drive_velocity_limits(cls) -> DriveVelocityLimits
```

**Explanation:** How fast the drive of the real robot may move this base.

**Returns:** `DriveVelocityLimits` — Returns `DriveVelocityLimits(translation=0.2, rotation=0.2)`.

**Implementation Details:**
- Key calls: `DriveVelocityLimits`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Overridden by: `semantic_digital_twin.robots.garmi.GarmiMobileBase.drive_velocity_limits`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:1129 (MobileBase.create_drive)`
- Test references: `test/semantic_digital_twin_test/test_specifications.py:701 (test_a_spawned_robot_drives_at_the_velocity_limits_its_mobile_base_declares)`

#### `MobileBase.create_drive`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L1115-L1136`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L1115-L1136) (22 LOC)

```python
@classmethod
def create_drive(cls, world: World, parent: KinematicStructureEntity, child: KinematicStructureEntity) -> TGenericDrive
```

**Explanation:** Create the drive this base declares, limited to `drive_velocity_limits`.

**Parameters:**
- `world`: `World` — The world the drive's degrees of freedom are added to.
- `parent`: `KinematicStructureEntity` — The body the base drives relative to.
- `child`: `KinematicStructureEntity` — The root of the base's robot.

**Returns:** `TGenericDrive` — The created drive.

**Implementation Details:**
- Key calls: `cls.get_drive_connection_type().create_with_dofs`, `cls.get_drive_connection_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/specifications/robots.py:210 (RobotSpecification._merge_behind_its_odometry)`

#### `MobileBase._setup_servos`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L1138-L1142`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L1138-L1142) (5 LOC)

```python
def _setup_servos(self) -> None
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.AbstractRobotPart._setup_servos`):** Declare the servos driving this part's joints in a physical simulation (see
`_declare_servo`). Does nothing by default: such a part is moved
kinematically.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.declare_drive_servos`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart._setup_servos`
- Overridden by: `semantic_digital_twin.robots.hsrb.HSRBMobileBase._setup_servos`, `semantic_digital_twin.robots.pr2.PR2MobileBase._setup_servos`, `semantic_digital_twin.robots.tiago.TiagoMujocoMobileBase._setup_servos`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:598 (HSRBMobileBase._setup_servos)`, `semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:687 (PR2MobileBase._setup_servos)`, `semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:1176 (TiagoMujocoMobileBase._setup_servos)`

#### `MobileBase.declare_drive_servos`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L1144-L1169`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L1144-L1169) (26 LOC)

```python
def declare_drive_servos(self, drive: WheeledDrive) -> None
```

**Explanation:** If `self.drive_servos` is defined, registers a `VelocityServo` actuator on every degree of freedom in `drive.active_dofs` via `_add_servo`, applying `rotation_gains` to `drive.yaw` and `translation_gains` to translational DOFs.

**Contract (Docstring):** Drive every degree of freedom the drive attaching this base to its `odom` is
commanded with, such as its translational velocities and its yaw, with the
velocity servos of `drive_servos`, if it has any.

**Parameters:**
- `drive`: `WheeledDrive` — The drive attaching this base's robot to its `odom`.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._add_servo`, `VelocityServo`, `PrefixedName`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:1142 (MobileBase._setup_servos)`

#### `MobileBase.base_R_front`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L1172-L1179`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L1172-L1179) (8 LOC)

```python
@property
def base_R_front(self) -> RotationMatrix
```

**Explanation:** The rotation from this base's own axes to the frame whose x-axis is its front.

A heading says where the front should point as its x-axis, so this is what turns
one into a base pose and, inverted the other way, reads one back off a base pose.

**Returns:** `RotationMatrix` — Returns `RotationMatrix.from_vectors(x=self.forward_axis, z=Vector3.Z())`.

**Implementation Details:**
- Key calls: `RotationMatrix.from_vectors`, `Vector3.Z`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:1192 (MobileBase.pose_facing)`
- Test references: `test/semantic_digital_twin_test/test_robots/test_pose_facing.py:282 (test_the_heading_of_a_base_pose_is_the_heading_it_was_placed_at)`

#### `MobileBase.pose_facing`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L1181-L1194`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L1181-L1194) (14 LOC)

```python
def pose_facing(self, *, heading: Pose | Pose2D) -> Pose
```

**Explanation:** Computes a base `Pose` in `heading.reference_frame` that preserves `heading`'s position while rotating by `heading.rotation_matrix @ self.base_R_front.inverse()` so the base's `forward_axis` points along `heading`'s X-axis.

**Contract (Docstring):** The base pose whose `forward_axis` points along `heading`.

`heading`'s orientation says where the robot's front should point, written as
its x-axis, so the same heading serves bases modelled with different axes. Its
position is kept as it is.

**Parameters:**
- `heading`: `Pose | Pose2D`

**Returns:** `Pose`

**Implementation Details:**
- Key calls: `HomogeneousTransformationMatrix.from_point_rotation_matrix`, `self.base_R_front.inverse`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 9)
- Polymorphic/dynamic production references: `coraplex/src/coraplex/robot_plans/actions/core/navigation.py:89 (NavigateAction.create_goal)`
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:240 (stand_facing)`, `test/coraplex_test/test_plan/test_robot_specific_plan_transformations.py:189 (assert_drives_differentially_to)`, `test/coraplex_test/test_plan/test_robot_specific_plan_transformations.py:351 (test_a_simulated_stretch_arrives_driving_with_its_differential_drive)`, `test/semantic_digital_twin_test/test_robots/test_pose_facing.py:207 (test_forward_axis_points_along_the_heading)`, `test/semantic_digital_twin_test/test_robots/test_pose_facing.py:229 (test_the_position_is_the_headings_own)` (+4 more)

#### `MobileBase.get_drive_connection_type`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L1197-L1203`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L1197-L1203) (7 LOC)

```python
@classmethod
def get_drive_connection_type(cls) -> type[TGenericDrive]
```

**Explanation:** The connection type attaching this mobile base to its `odom` frame.

Resolved from the generic drive parameter bound by the concrete mobile base.

**Returns:** `type[TGenericDrive]` — Returns `get_generic_type_parameters(cls, MobileBase)[0]`.

**Implementation Details:**
- Key calls: `get_generic_type_parameters`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:1130 (MobileBase.create_drive)`
- Test references: `test/conftest.py:537 (world_with_urdf_factory)`, `test/semantic_digital_twin_test/test_robots/test_drive_connection_type.py:19 (test_mobile_base_reports_its_bound_drive)`, `test/semantic_digital_twin_test/test_robots/test_drive_connection_type.py:20 (test_mobile_base_reports_its_bound_drive)`

#### `MobileBase.bounding_box`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L1206-L1209`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L1206-L1209) (4 LOC)

```python
@property
def bounding_box(self) -> VolumetricBoundingBox
```

**Explanation:** Computes the `VolumetricBoundingBox` of `self.root.collision` transformed into `self._world.root`.

**Returns:** `VolumetricBoundingBox`

**Implementation Details:**
- Key calls: `self.root.collision.as_bounding_box_collection_in_frame(self._world.root).bounding_box`, `self.root.collision.as_bounding_box_collection_in_frame`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 7, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:1218 (MobileBase.base_radius)`

#### `MobileBase.base_radius`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L1212-L1218`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L1212-L1218) (7 LOC)

```python
@property
def base_radius(self) -> float
```

**Explanation:** Approximates the mobile base's footprint radius in meters as the mean of half its bounding-box depth and half its bounding-box width.

**Contract (Docstring):** Approximates the radius of the mobile base, as the average between the radius in the x and y axis.

**Returns:** `float` — The approximate radius of the mobile base, in meters.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 1)
- Polymorphic/dynamic production references: `coraplex/src/coraplex/locations/costmaps.py:515 (OccupancyCostmap.default_map)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:794 (Floor.navigable_space)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_gcs.py:651 (test_a_robot_navigates_only_where_its_base_keeps_its_margin_from_obstacles)`

### Class `AbstractRobot`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L1222-L1712`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L1222-L1712) | **Bases:** `Agent`, `HasRobotParts`, `ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 50 prod, 50 test

This implementation was initially introduced in https://github.com/cram2/cognitive_robot_abstract_machine/pull/290
To see a more detailed account of the reasoning, refer to that PRs description.

---------------------------------------------------------------------------------------------

Specification of an abstract robot and its semantic annotations.

This class serves as the foundation for robot handling within the framework,
designed to ensure consistency and expressiveness in robot definitions.

Design Evolution and Rationale
------------------------------
Before settling on the current architecture, two primary approaches were
considered for representing diverse robot structures:

1.  **Unified Base Class**: Providing every robot part with all possible
    fields (e.g., arms, torso, mobile base) regardless of actual hardware.
    This was rejected because it led to redundant data, confusing APIs where
    most fields remained `None`, and a significant maintenance burden to
    keep duplicated information synchronized.
2.  **Specialized Structures (Chosen)**: Defining only the fields relevant
    to a specific robot part (e.g., `Tracy.arms`, but
    `PR2.mobile_base.torso.arms`). This approach was chosen because it
    accurately describes any robot structure without duplication.

To overcome the lack of deep type-hinting in specialized structures, the
framework utilizes Python Generics and the `SubclassSafeGeneric` pattern.
While this involves more "under-the-hood" complexity, it was judged
superior to alternatives like `typing.Annotated` or manual field
overrides, which require excessive boilerplate and increase the risk of
developer error.

Implementation and Automation
-----------------------------
To reduce the learning curve and prevent invalid world states, several
critical processes are automated:

*   **Synchronization**: The framework automatically handles the order in
    which semantic annotations are added to the world, removing the need
    for developers to understand complex internal synchronization
    requirements.
*   **Initialization**: Sub-parts are automatically instantiated based on
    generic type hints, ensuring that robot structures are valid by
    construction.

Rules for Implementing a New Robot
----------------------------------
When implementing a new robot, follow these three rules:

1.  **Map Concepts**: Create a new class for every distinct part of the
    robot defined in `robot_parts.py`.
2.  **Define Hierarchy**: Use mixins and generics to define direct
    parent-child relationships (e.g.,
    `PR2RightArm(HasEndEffector[PR2RightGripper])`).
3.  **Implement Abstract Methods**: Fill in the required abstract methods.
    If a method does not apply (e.g., no hardware interface), a simple
    `pass` is sufficient.

Validation
----------
Call the `validate()` method to confirm that all fields are plausibly
filled and that the robot can be synchronized without issues.

#### `AbstractRobot.is_in_collision`

- **Kind:** `property` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L1289-L1301`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L1289-L1301) (13 LOC)

```python
@property
def is_in_collision(self) -> bool
```

**Explanation:** Read-only property returning `any((contact.distance < collision_manager.get_violated_distance(contact.body_a, contact.body_b) for contact in collision_manager.compute_collisions().contacts if contact.body_a in `.

**Returns:** `bool` — Whether any body of this robot is below the violated distance the active collision rules set for it.

**Implementation Details:**
- Key calls: `any`, `collision_manager.get_violated_distance`, `collision_manager.compute_collisions`, `set`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (5 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 5)
- Test references: `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:354 (test_robot_is_in_collision_reports_a_contact_of_its_own)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:388 (test_robot_is_not_in_collision_while_it_keeps_its_distance)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:432 (test_robot_is_not_in_collision_exactly_at_the_violated_distance)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:444 (test_robot_is_not_in_collision_when_nothing_is_checked)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:473 (test_robot_within_a_buffer_zone_is_not_yet_in_collision)`

#### `AbstractRobot.is_within_an_external_buffer_zone`

- **Kind:** `property` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L1304-L1316`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L1304-L1316) (13 LOC)

```python
@property
def is_within_an_external_buffer_zone(self) -> bool
```

**Explanation:** Read-only property returning `any((contact.distance < collision_manager.get_buffer_zone_distance(contact.body_a, contact.body_b) for contact in collision_manager.compute_collisions().contacts if (contact.body_a`.

**Returns:** `bool` — Whether any body of this robot is closer to a body outside it than the buffer-zone distance the active collision rules keep between the two.

**Implementation Details:**
- Key calls: `any`, `collision_manager.get_buffer_zone_distance`, `collision_manager.compute_collisions`, `set`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (3 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Test references: `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:472 (test_robot_within_a_buffer_zone_is_not_yet_in_collision)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:516 (test_robot_is_not_within_a_buffer_zone_exactly_at_its_distance)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:539 (test_robot_close_to_itself_is_not_within_an_external_buffer_zone)`

#### `AbstractRobot.get_ros_file_path`

- **Kind:** `abstract_classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L1320-L1324`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L1320-L1324) (5 LOC)

```python
@classmethod
@abstractmethod
def get_ros_file_path(cls) -> str
```

**Explanation:** Returns a ROS file path pointing to the description of this robot, for example a
URDF file.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 7)
- Overridden by: `semantic_digital_twin.robots.armar7.Armar7.get_ros_file_path`, `semantic_digital_twin.robots.daisy.DAiSy.get_ros_file_path`, `semantic_digital_twin.robots.garmi.Garmi.get_ros_file_path`, `semantic_digital_twin.robots.hsrb.HSRB.get_ros_file_path`, `semantic_digital_twin.robots.icub3.ICub3.get_ros_file_path`, `semantic_digital_twin.robots.justin.Justin.get_ros_file_path`, `semantic_digital_twin.robots.minimal_robot.MinimalRobot.get_ros_file_path`, `semantic_digital_twin.robots.mmp_dresden.MMPDresden.get_ros_file_path` (+6 more)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:1334 (AbstractRobot.is_description_installed)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:1360 (AbstractRobot.from_description)`
- Test references: `test/conftest.py:541 (world_with_urdf_factory)`, `test/giskardpy_test/test_ros2_stuff/test_launcher_robot_description.py:138 (test_a_standalone_launcher_uses_the_description_its_robot_class_declares)`, `test/semantic_digital_twin_test/test_robots/test_lidar_annotation.py:45 (LidarCase.annotate_own_world)`, `test/semantic_digital_twin_test/test_robots/test_pose_facing.py:88 (description_is_available)`, `test/semantic_digital_twin_test/test_robots/test_robot_joint_names.py:58 (robot_world)` (+2 more)

#### `AbstractRobot.is_description_installed`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L1327-L1337`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L1327-L1337) (11 LOC)

```python
@classmethod
def is_description_installed(cls) -> bool
```

**Explanation:** Classmethod that resolves `cls.get_ros_file_path()` via `CompositePathResolver` and returns whether the resulting path exists on disk, catching `PathResolutionError` and returning `False`.

**Returns:** `bool` — Whether the file `get_ros_file_path` points to is on this machine.

**Implementation Details:**
- Key calls: `os.path.isfile`, `CompositePathResolver().resolve`, `CompositePathResolver`, `cls.get_ros_file_path`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 13)
- Cross-package callers: `experiments/src/experiments/daisy_gripper_demo/test_demo.py:14 (main)`
- Test references: `test/conftest.py:610 (tracy_world)`, `test/conftest.py:643 (daisy_world)`, `test/coraplex_test/test_hsr_mujoco_demo.py:25 (<module>)`, `test/experiments_test/daisy_gripper_demo_test/test_demo.py:42 (<module>)`, `test/giskardpy_test/test_executor/test_mujoco_live_control.py:37 (<module>)` (+8 more)

#### `AbstractRobot.uses_visual_as_collision_backup`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L1340-L1349`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L1340-L1349) (10 LOC)

```python
@classproperty
def uses_visual_as_collision_backup(cls) -> bool
```

**Explanation:** Override where the description leaves cosmetic parts, such as covers, drawn but
not described for contact, which otherwise leaves them invisible to collision
checking even though they bound the robot's real shape.

**Returns:** `bool` — Whether links of this robot's description that carry no collision geometry collide with their visual geometry instead.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 1)
- Overridden by: `semantic_digital_twin.robots.garmi.Garmi.uses_visual_as_collision_backup`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:1366 (AbstractRobot.from_description)`
- Test references: `test/conftest.py:544 (world_with_urdf_factory)`

#### `AbstractRobot.from_description`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L1352-L1368`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L1352-L1368) (17 LOC)

```python
@classmethod
def from_description(cls) -> Self
```

**Explanation:** Implementation defined in source.

**Returns:** `Self` — This robot, in a world holding nothing but it, read from its own description: the URDF `get_ros_file_path` points to, unless the robot is described in another format.

**Implementation Details:**
- Key calls: `cls.from_world`, `URDFParser.from_file(description_file_path, use_visual_as_collision_backup=cls.uses_visual_as_collision_backup).create_w`, `URDFParser.from_file`, `RobotDescriptionMissingError`, `cls.get_ros_file_path`
- Raises: `RobotDescriptionMissingError` (If this robot declares no description file.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `semantic_digital_twin.robots.tiago.TiagoMujoco.from_description`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/specifications/robots.py:172 (RobotSpecification._create_described_robot)`

#### `AbstractRobot._get_root_body_name`

- **Kind:** `abstract_classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L1372-L1376`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L1372-L1376) (5 LOC)

```python
@classmethod
@abstractmethod
def _get_root_body_name(cls) -> str
```

**Explanation:** Returns the name of the root body of the robot in the world, which serves as the
entry point for traversing the robot's kinematic structure.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.robots.armar7.Armar7._get_root_body_name`, `semantic_digital_twin.robots.daisy.DAiSy._get_root_body_name`, `semantic_digital_twin.robots.garmi.Garmi._get_root_body_name`, `semantic_digital_twin.robots.hsrb.HSRB._get_root_body_name`, `semantic_digital_twin.robots.icub3.ICub3._get_root_body_name`, `semantic_digital_twin.robots.justin.Justin._get_root_body_name`, `semantic_digital_twin.robots.minimal_robot.MinimalRobot._get_root_body_name`, `semantic_digital_twin.robots.mmp_dresden.MMPDresden._get_root_body_name` (+6 more)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:1401 (AbstractRobot.from_branch_in_world)`

#### `AbstractRobot.setup_robot_part_semantic_annotations`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L1378-L1382`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L1378-L1382) (5 LOC)

```python
def setup_robot_part_semantic_annotations(self) -> None
```

**Explanation:** Sets up the semantic annotations for all robot parts of this robot.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().setup_robot_part_semantic_annotations`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 2, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.HasRobotParts.setup_robot_part_semantic_annotations`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/minimal_robot.py:51 (MinimalRobot.from_branch_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:1407 (AbstractRobot.from_branch_in_world)`

#### `AbstractRobot.from_world`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L1385-L1389`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L1385-L1389) (5 LOC)

```python
@classmethod
def from_world(cls, world: World) -> Self
```

**Explanation:** Primary classmethod entry point for constructing a typed `AbstractRobot` semantic annotation from an entire `World` by delegating to `cls.from_branch_in_world(world.root)`. Heavily used across `coraplex` and `experiments`.

**Contract (Docstring):** Creates a robot from a world.

**Parameters:**
- `world`: `World`

**Returns:** `Self`

**Implementation Details:**
- Key calls: `cls.from_branch_in_world`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (11 sites) (cross-pkg: 11, intra-pkg: 4, dynamic: 1, tests: 30)
- Cross-package callers: `coraplex/demos/coraplex_real_tracy/demo.py:83 (<module>)`, `coraplex/demos/coraplex_tracy_montessori_demo/demo.py:319 (MontessoriScene.build_world)`, `coraplex/src/coraplex/training_environments/training_environment.py:190 (MoveToReachTrainingEnvironment.setup_world)`, `experiments/src/experiments/ormatic_experiments/reliability.py:53 (_build_hsrb_world)`, `experiments/src/experiments/querying.py:187 (build_executor)`, `experiments/src/experiments/robocasa_kitchen_demo.py:367 (_spawn_robot_and_prepare_pick_up)` (+5 more)
- Intra-package callers: `semantic_digital_twin/scripts/new_robot_integration_helper.py:31 (<module>)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/utils.py:59 (create_hsrb_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:1363 (AbstractRobot.from_description)`, `semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:1214 (TiagoMujoco.from_description)`
- Test references: `test/conftest.py:310 (cylinder_bot_world)`, `test/conftest.py:467 (self_collision_bot_world)`, `test/conftest.py:499 (cylinder_bot_diff_world)`, `test/conftest.py:549 (world_with_urdf_factory)`, `test/conftest.py:614 (tracy_world)` (+25 more)

#### `AbstractRobot.from_branch_in_world`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L1392-L1415`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L1392-L1415) (24 LOC)

```python
@classmethod
def from_branch_in_world(cls, branch_root: KinematicStructureEntity) -> Self
```

**Explanation:** Creates a robot from a branch in a world.

This is useful when you have multiple of the same robots in the same world,
which would normally cause naming conflicts.

**Parameters:**
- `branch_root`: `KinematicStructureEntity`

**Returns:** `Self` — Returns `self`.

**Implementation Details:**
- Key calls: `world.modify_world`, `cls`, `self.setup_robot_part_semantic_annotations`, `world.add_semantic_annotation_recursively`, `robot_part.setup_hardware_interfaces`, `robot_part.add_joint_states`, `robot_part.setup_joint_states`, `robot_part._setup_servos`, `self._setup_collision_rules`, `self._setup_velocity_limits` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Overridden by: `semantic_digital_twin.robots.minimal_robot.MinimalRobot.from_branch_in_world`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:1389 (AbstractRobot.from_world)`
- Test references: `test/semantic_digital_twin_test/test_specifications.py:910 (RobotBelowTheRootOfItsDescription.from_world)`

#### `AbstractRobot.controlled_connections`

- **Kind:** `property` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L1418-L1426`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L1418-L1426) (9 LOC)

```python
@property
def controlled_connections(self) -> list[ActiveConnection]
```

**Explanation:** A subset of the robot's connections that are controlled by a controller.

**Returns:** `list[ActiveConnection]` — Returns `[connection for connection in self.connections if isinstance(connection, ActiveConnection) and connection.is_controlled]`.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/giskardpy_test/test_qp/test_dof_limits.py:413 (test_compute_horizon_bounds_flat_at_center)`, `test/giskardpy_test/test_qp/test_qp_controller_config.py:196 (test_peak_acceleration_follows_the_braking_time_at_every_control_frequency)`

#### `AbstractRobot.degrees_of_freedom_with_hardware_interface`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L1429-L1441`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L1429-L1441) (13 LOC)

```python
@property
def degrees_of_freedom_with_hardware_interface(self) -> list[DegreeOfFreedom]
```

**Explanation:** The number of degrees of freedom of the robot, which is the sum of the degrees
of freedom of all its end_effectors.

**Returns:** `list[DegreeOfFreedom]` — Returns `dofs_with_hardware_interfaces`.

**Implementation Details:**
- Key calls: `dofs_with_hardware_interfaces.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:451 (AllowDefaultInCollision.set_robot_to_default_state)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:518 (AllowAlwaysInCollision.set_robot_to_rnd_state)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:643 (AllowNeverInCollision.set_robot_to_rnd_state)`
- Test references: `test/semantic_digital_twin_test/test_robots/test_world_pr2.py:782 (test_pr2_degrees_of_freedom_with_hardware_interface)`

#### `AbstractRobot.validate`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L1443-L1481`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L1443-L1481) (39 LOC)

```python
def validate(self) -> bool
```

**Explanation:** Validates robot annotation integrity by checking that `deepcopy(self._world)` preserves the exact entity hash set (`CopiedWorldDiffersFromOriginalError`), that a default camera is designated whenever cameras are declared (`MissingDefaultCameraError`), that every part's `_robot` points back to `self` (`RobotPartBelongsToAnotherRobotError`), and that all `RobotPartMixin` checks pass. Currently unreferenced.

**Contract (Docstring):** Validate world identity, camera defaults, part ownership, and mixin constraints.

Robots without declared cameras need no default camera.

**Returns:** `bool` — Whether every robot annotation constraint holds.

**Implementation Details:**
- Key calls: `RobotPartBelongsToAnotherRobotError`, `isinstance`, `part.validate`, `self.get_default_camera`, `MissingDefaultCameraError`, `type`, `CopiedWorldDiffersFromOriginalError`, `sorted`, `set`, `self_world_copy._world_entity_hash_table.keys` (+2 more)
- Raises: `CopiedWorldDiffersFromOriginalError` (If deepcopying the world does not reproduce the original world's entities.); `MissingDefaultCameraError` (If the robot declares cameras but marks none of them as its default camera.); `RobotPartBelongsToAnotherRobotError` (If a robot part refers to a robot other than this one.)

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `AbstractRobot._setup_velocity_limits`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L1483-L1490`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L1483-L1490) (8 LOC)

```python
def _setup_velocity_limits(self) -> None
```

**Explanation:** Sets up velocity limits for 1-DOF connections in the robot.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.tighten_dof_velocity_limits_proportionally`, `defaultdict`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.robots.armar7.Armar7._setup_velocity_limits`, `semantic_digital_twin.robots.daisy.DAiSy._setup_velocity_limits`, `semantic_digital_twin.robots.garmi.Garmi._setup_velocity_limits`, `semantic_digital_twin.robots.hsrb.HSRB._setup_velocity_limits`, `semantic_digital_twin.robots.minimal_robot.MinimalRobot._setup_velocity_limits`, `semantic_digital_twin.robots.mmp_dresden.MMPDresden._setup_velocity_limits`, `semantic_digital_twin.robots.pr2.PR2._setup_velocity_limits`, `semantic_digital_twin.robots.stretch.Stretch._setup_velocity_limits` (+4 more)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:1414 (AbstractRobot.from_branch_in_world)`

#### `AbstractRobot.drive`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L1493-L1500`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L1493-L1500) (8 LOC)

```python
@property
def drive(self) -> WheeledDrive | None
```

**Explanation:** Property returning `self.root.parent_connection` if it is a `WheeledDrive`, or `None` for fixed-base or non-wheeled robots.

**Contract (Docstring):** The connection which the robot uses for driving.

**Returns:** `WheeledDrive | None`

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 3, dynamic: 1, tests: 20)
- Cross-package callers: `coraplex/src/coraplex/robot_plans/robot_specific_plan_transformations.py:96 (DriveWithTheDifferentialDrive.is_applicable)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:1080 (MobileBase.drive)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:1082 (MobileBase.drive)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:1139 (MobileBase._setup_servos)`
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1758 (robot_without_differential_drive_context)`, `test/cramph_test/test_executor/test_pacer.py:314 (test_waiting_covers_the_servos_moving_a_robots_base)`, `test/semantic_digital_twin_test/test_robots/test_drive_connection_type.py:33 (test_a_mobile_base_is_moved_by_the_drive_of_its_robot)`, `test/semantic_digital_twin_test/test_robots/test_drive_connection_type.py:43 (test_a_mobile_base_of_a_robot_attached_without_a_drive_has_no_drive)`, `test/semantic_digital_twin_test/test_robots/test_hsr_mujoco.py:131 (test_every_commanded_joint_the_hand_and_the_drive_are_driven_by_one_servo)` (+15 more)

#### `AbstractRobot.set_root_pose`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L1502-L1520`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L1502-L1520) (19 LOC)

```python
def set_root_pose(self, pose: Pose) -> None
```

**Explanation:** Place the robot's root at `pose`.

A pose that is not already expressed in the root connection's parent frame is
converted into it, so the robot lands at `pose` no matter how many frames (an
`odom`, for example) sit between that frame and the pose's own.

> **Note:** A drive that cannot represent every degree of freedom applies only what
    it can, so the root reaches `pose` only within the drive's own limits.

**Parameters:**
- `pose`: `Pose` — The pose the robot's root should end up at.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._world.transform`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (3 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Test references: `test/semantic_digital_twin_test/test_robots/test_root_pose_placement.py:47 (test_root_reaches_a_world_pose_through_a_displaced_odom)`, `test/semantic_digital_twin_test/test_robots/test_root_pose_placement.py:58 (test_root_reaches_a_world_pose_through_an_undisplaced_odom)`, `test/semantic_digital_twin_test/test_robots/test_root_pose_placement.py:75 (test_pose_in_the_root_connection_parent_frame_is_applied_unchanged)`

#### `AbstractRobot._one_dof_connections`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L1523-L1534`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L1523-L1534) (12 LOC)

```python
@property
def _one_dof_connections(self) -> list[ActiveConnection1DOF]
```

**Explanation:** All 1-DOF active connections that belong to this robot.

Velocity limit adjustments must only touch the robot's own joints, never
unrelated environment joints (drawers, doors, ...) in the same world.

**Returns:** `list[ActiveConnection1DOF]` — Returns `[connection for connection in self.connections if isinstance(connection, ActiveConnection1DOF)]`.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:1552 (AbstractRobot.tighten_dof_velocity_limits_of_1dof_connections)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:1581 (AbstractRobot.tighten_dof_velocity_limits_proportionally)`, `semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:553 (Tracy._setup_velocity_limits)`, `semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:564 (Tracy._setup_velocity_limits)`

#### `AbstractRobot.tighten_dof_velocity_limits_of_1dof_connections`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L1536-L1560`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L1536-L1560) (25 LOC)

```python
def tighten_dof_velocity_limits_of_1dof_connections(self, new_limits: defaultdict[ActiveConnection1DOF, float]) -> None
```

**Explanation:** Iterates over every 1-DOF active connection in `self._one_dof_connections` and overwrites its `raw_dof` symmetric velocity bounds (`-new_limits[connection]` to `+new_limits[connection]`) via `_overwrite_dof_limits`.

**Contract (Docstring):** Convenience method for tightening the velocity limits of all one degree-of-
freedom (1DOF) active connections in the system.

The method iterates through all connections of type `ActiveConnection1DOF` and
configures their velocity limits by overwriting the existing lower and upper
limit values with the provided ones.

**Parameters:**
- `new_limits`: `defaultdict[ActiveConnection1DOF, float]` — A dictionary linking 1DOF connections to their corresponding new velocity limits. The keys are of type `ActiveConnection1DOF`, and the values represent the new velocity limits specific to each connection.

**Returns:** `None`

**Implementation Details:**
- Key calls: `connection.raw_dof._overwrite_dof_limits`, `DerivativeMap`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (10 sites) (cross-pkg: 0, intra-pkg: 10, dynamic: 0, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:765 (Garmi._setup_velocity_limits)`, `semantic_digital_twin/src/semantic_digital_twin/robots/hsrb.py:686 (HSRB._setup_velocity_limits)`, `semantic_digital_twin/src/semantic_digital_twin/robots/minimal_robot.py:63 (MinimalRobot._setup_velocity_limits)`, `semantic_digital_twin/src/semantic_digital_twin/robots/mmp_dresden.py:293 (MMPDresden._setup_velocity_limits)`, `semantic_digital_twin/src/semantic_digital_twin/robots/pr2.py:729 (PR2._setup_velocity_limits)`, `semantic_digital_twin/src/semantic_digital_twin/robots/stretch.py:548 (Stretch._setup_velocity_limits)` (+4 more)
- Test references: `test/semantic_digital_twin_test/test_robots/test_world_pr2.py:499 (test_pr2_tighten_dof_velocity_limits_of_1dof_connections)`, `test/semantic_digital_twin_test/test_robots/test_world_pr2.py:505 (test_pr2_tighten_dof_velocity_limits_of_1dof_connections)`

#### `AbstractRobot.tighten_dof_velocity_limits_proportionally`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L1562-L1597`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L1562-L1597) (36 LOC)

```python
def tighten_dof_velocity_limits_proportionally(self, maximum_velocity: float) -> None
```

**Explanation:** Finds all 1-DOF active connections with defined upper velocity limits, computes `scale_factor = maximum_velocity / original_maximum` (returning early if already `<= maximum_velocity` or none have limits), and scales each connection's symmetric velocity bounds by `scale_factor` to preserve relative joint speed ratios.

**Contract (Docstring):** Tightens the velocity limits of all 1-DOF active connections proportionally,
preserving the relative magnitudes defined in the original robot description.

The joint with the highest current velocity limit is mapped to
`maximum_velocity`; all others are scaled by the same factor.
Joints with no velocity limit are left unchanged.

If the current maximum is already at or below `maximum_velocity`,
no changes are applied.

**Parameters:**
- `maximum_velocity`: `float` — The target velocity for the joint with the highest current velocity limit.

**Returns:** `None`

**Implementation Details:**
- Key calls: `connection.raw_dof._overwrite_dof_limits`, `DerivativeMap`, `max`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 4)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/daisy.py:508 (DAiSy._setup_velocity_limits)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:1490 (AbstractRobot._setup_velocity_limits)`
- Test references: `test/semantic_digital_twin_test/test_robots/test_world_pr2.py:538 (test_pr2_tighten_dof_velocity_limits_proportionally)`, `test/semantic_digital_twin_test/test_robots/test_world_pr2.py:576 (test_pr2_tighten_dof_velocity_limits_proportionally_preserves_ratios)`, `test/semantic_digital_twin_test/test_robots/test_world_pr2.py:601 (test_pr2_tighten_dof_velocity_limits_proportionally_no_op_when_within_bounds)`, `test/semantic_digital_twin_test/test_robots/test_world_pr2.py:606 (test_pr2_tighten_dof_velocity_limits_proportionally_no_op_when_within_bounds)`

#### `AbstractRobot.all_end_effectors`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L1600-L1604`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L1600-L1604) (5 LOC)

```python
@property
def all_end_effectors(self) -> list[EndEffector]
```

**Explanation:** Property returning every `EndEffector` instance collected in `self._robot_parts`, regardless of nesting depth within the robot's part hierarchy.

**Returns:** `list[EndEffector]` — Every end effector of this robot, wherever it sits in the robot's parts.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 1, dynamic: 1, tests: 0)
- Overridden by: `semantic_digital_twin.robots.daisy.DAiSy.all_end_effectors`, `semantic_digital_twin.robots.tracy.Tracy.all_end_effectors`
- Cross-package callers: `coraplex/src/coraplex/griplink_grippers.py:34 (DriveGriplinkGrippersThroughTheirActionServers.is_applicable)`, `coraplex/src/coraplex/robotiq_grippers.py:40 (DriveRobotiqGrippersThroughTheirActionServers.is_applicable)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:677 (AllowCollisionBetweenFingers._update)`

#### `AbstractRobot.all_arms`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L1607-L1611`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L1607-L1611) (5 LOC)

```python
@property
def all_arms(self) -> list[Arm]
```

**Explanation:** Property returning every `Arm` instance present in `self._robot_parts`. One of the most heavily used cross-package APIs in `coraplex` actions (e.g., `CarryAction`, `TransportAction`) and demos.

**Returns:** `list[Arm]` — Every arm of this robot, wherever it sits in the robot's parts.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (25 sites) (cross-pkg: 25, intra-pkg: 1, dynamic: 24, tests: 109)
- Cross-package callers: `coraplex/demos/coraplex_tracy_montessori_demo/demo.py:323 (MontessoriScene.build_world)`, `coraplex/src/coraplex/robot_plans/actions/composite/carrying.py:47 (CarryAction.create_steps)`, `coraplex/src/coraplex/robot_plans/actions/composite/transporting.py:119 (TransportAction.create_steps)`, `coraplex/src/coraplex/robot_plans/actions/composite/transporting.py:117 (TransportAction.create_steps)`, `coraplex/src/coraplex/robot_plans/actions/composite/transporting.py:115 (TransportAction.create_steps)`, `coraplex/src/coraplex/robot_plans/plan_transformations.py:255 (OpenDrawerBeforePickUp.nodes_to_insert)` (+19 more)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:548 (Tracy._setup_velocity_limits)`
- Test references: `test/coraplex_test/conftest.py:79 (left_or_only_arm)`, `test/coraplex_test/conftest.py:86 (right_or_only_arm)`, `test/coraplex_test/test_bowl_and_cup.py:272 (transport_plan)`, `test/coraplex_test/test_bowl_and_cup.py:250 (transport_plan)`, `test/coraplex_test/test_bowl_and_cup.py:238 (transport_plan)` (+104 more)

#### `AbstractRobot.all_sensors`

- **Kind:** `property` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L1614-L1618`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L1614-L1618) (5 LOC)

```python
@property
def all_sensors(self) -> list[Sensor]
```

**Explanation:** Read-only property returning `[part for part in self._robot_parts if isinstance(part, Sensor)]`.

**Returns:** `list[Sensor]` — Every sensor of this robot, wherever it sits in the robot's parts.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (6 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 6)
- Test references: `test/semantic_digital_twin_test/test_robots/test_lidar_annotation.py:87 (test_the_lidar_is_one_of_the_robots_sensors)`, `test/semantic_digital_twin_test/test_robots/test_world_pr2.py:411 (test_pr2_semantic_annotation)`, `test/semantic_digital_twin_test/test_robots/test_world_pr2.py:416 (test_pr2_semantic_annotation)`, `test/semantic_digital_twin_test/test_robots/test_world_pr2.py:417 (test_pr2_semantic_annotation)`, `test/semantic_digital_twin_test/test_robots/test_world_pr2.py:481 (test_tracy_semantic_annotation)` (+1 more)

#### `AbstractRobot._parts_with_input_source`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L1623-L1634`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L1623-L1634) (12 LOC)

```python
@property
def _parts_with_input_source(self) -> list[HasInputSource]
```

**Explanation:** The parts that can be told where they are read from.

> **Note:** Asked for explicitly rather than through a method every part answers,
    because a method on `AbstractRobotPart` would shadow the mixin's.

**Returns:** `list[HasInputSource]` — Returns `[robot_part for robot_part in self._robot_parts if isinstance(robot_part, HasInputSource)]`.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:1644 (AbstractRobot.use_real_sources)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:1653 (AbstractRobot.use_simulated_sources)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:1666 (AbstractRobot.get_input_synchronizers)`

#### `AbstractRobot.use_real_sources`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L1636-L1647`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L1636-L1647) (12 LOC)

```python
def use_real_sources(self, node: Node) -> None
```

**Explanation:** Iterates over all parts in `self._parts_with_input_source` that declare a non-`None` `topic_name` and binds each to its live ROS input stream via `robot_part.use_real_source(node)`.

**Contract (Docstring):** Read every part that declares a topic from what this robot publishes there.

Parts that declare no topic keep reading the world they stand in.

**Parameters:**
- `node`: `Node` — The ros node the messages are received on.

**Returns:** `None`

**Implementation Details:**
- Key calls: `robot_part.use_real_source`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 6)
- Cross-package callers: `giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:216 (ClosedLoopRobotInterfaceConfig.sync_robot_parts)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_robot_input_sources.py:38 (test_switching_a_robot_reads_every_part_declaring_a_topic_from_the_robot)`, `test/semantic_digital_twin_test/test_ros/test_robot_input_sources.py:47 (test_a_lidar_declaring_no_topic_keeps_reading_the_world_it_stands_in)`, `test/semantic_digital_twin_test/test_ros/test_robot_input_sources.py:67 (test_a_switched_robot_reads_the_topics_its_parts_declare)`, `test/semantic_digital_twin_test/test_ros/test_robot_input_sources.py:74 (test_a_switched_chain_writes_only_its_own_joints)`, `test/semantic_digital_twin_test/test_ros/test_robot_input_sources.py:89 (test_a_robot_read_by_both_loops_subscribes_to_its_joint_states_once)` (+1 more)

#### `AbstractRobot.use_simulated_sources`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L1649-L1654`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L1649-L1654) (6 LOC)

```python
def use_simulated_sources(self) -> None
```

**Explanation:** Read every part of this robot from the world it stands in again.

**Returns:** `None`

**Implementation Details:**
- Key calls: `robot_part.use_simulated_source`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/semantic_digital_twin_test/test_robots/test_input_source.py:299 (test_a_switched_robot_reads_the_world_it_stands_in_again)`

#### `AbstractRobot.get_input_synchronizers`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L1656-L1668`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L1656-L1668) (13 LOC)

```python
def get_input_synchronizers(self) -> list[InputSynchronizer]
```

**Explanation:** A part read from the world it stands in needs nothing applied, so a fully
simulated robot has no inputs.

**Returns:** `list[InputSynchronizer]` — The inputs a loop has to apply to keep this robot's parts on what the real robot reports.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 5)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/input_synchronization.py:94 (WorldStateInputs.add_robot_inputs)`
- Test references: `test/semantic_digital_twin_test/test_robots/test_input_source.py:284 (test_an_annotated_robot_has_nothing_to_apply)`, `test/semantic_digital_twin_test/test_robots/test_input_source.py:292 (test_a_part_read_from_the_robot_becomes_an_input_to_apply)`, `test/semantic_digital_twin_test/test_robots/test_input_source.py:302 (test_a_switched_robot_reads_the_world_it_stands_in_again)`, `test/semantic_digital_twin_test/test_ros/test_robot_input_sources.py:62 (test_a_switched_lidar_is_not_an_input_a_loop_applies)`, `test/semantic_digital_twin_test/test_ros/test_robot_input_sources.py:115 (test_every_part_read_from_the_robot_is_an_input_to_apply)`

#### `AbstractRobot.get_torso`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L1670-L1672`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L1670-L1672) (3 LOC)

```python
def get_torso(self) -> Torso
```

**Explanation:** Extracts and returns the unique `Torso` instance from `self._robot_parts` (raising `ValueError` via unpacking if zero or multiple torsos exist).

**Returns:** `Torso`

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 0, dynamic: 0, tests: 5)
- Cross-package callers: `coraplex/src/coraplex/robot_plans/actions/core/navigation.py:105 (LookAtAction.create_steps)`, `coraplex/src/coraplex/robot_plans/actions/core/robot_body.py:62 (MoveTorsoAction.create_steps)`
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:362 (test_move_torso_multi)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1461 (test_move_torso_runs_the_joint_goal_of_the_requested_state)`, `test/coraplex_test/test_plan/test_language.py:275 (test_try_in_order_recovers_from_a_failing_code_step)`, `test/coraplex_test/test_plan/test_plan_statechart.py:95 (RecordingLocationInFrontOfTheRobot.candidates)`, `test/coraplex_test/test_plan/test_plan_statechart.py:144 (test_an_underspecified_action_is_grounded_against_the_world_the_steps_before_left)`

#### `AbstractRobot.get_torso_if_specified`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L1674-L1681`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L1674-L1681) (8 LOC)

```python
def get_torso_if_specified(self) -> Torso | None
```

**Explanation:** Implementation defined in source.

**Returns:** `Torso | None` — The robot's torso, or None for a robot built without one.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `AbstractRobot.get_left_arm_if_specified`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L1683-L1689`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L1683-L1689) (7 LOC)

```python
def get_left_arm_if_specified(self) -> Arm | None
```

**Explanation:** Returns `self.left_arm` if `self` mixes in `HasLeftRightArm`, otherwise searches `self._robot_parts` for the first part mixing in `HasLeftRightArm` and returns its `left_arm`, or `None` if no left/right arm mixin is present.

**Returns:** `Arm | None`

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Polymorphic/dynamic production references: `coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:346 (GarmiCleanUpDemonstration.build_statechart)`
- Test references: `test/coraplex_test/conftest.py:79 (left_or_only_arm)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:2497 (cup_for_each_arm)`

#### `AbstractRobot.get_right_arm_if_specified`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L1691-L1697`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L1691-L1697) (7 LOC)

```python
def get_right_arm_if_specified(self) -> Arm | None
```

**Explanation:** Returns `self.right_arm` if `self` mixes in `HasLeftRightArm`, otherwise searches `self._robot_parts` for the first `HasLeftRightArm` sub-part and returns its `right_arm`, or `None` if absent.

**Returns:** `Arm | None`

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 1, tests: 2)
- Cross-package callers: `coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:471 (PouringAction._effective_pour_side)`
- Test references: `test/coraplex_test/conftest.py:86 (right_or_only_arm)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:2498 (cup_for_each_arm)`

#### `AbstractRobot.get_default_camera`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L1699-L1706`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L1699-L1706) (8 LOC)

```python
def get_default_camera(self) -> RobotCamera
```

**Explanation:** Scans `self._robot_parts` for the `RobotCamera` marked with `default_camera=True` and returns it, raising `MissingDefaultCameraError(type(self))` if none is configured.

**Contract (Docstring):** Returns the default camera of the robot.

**Returns:** `RobotCamera`

**Implementation Details:**
- Key calls: `MissingDefaultCameraError`, `type`, `isinstance`
- Raises: `MissingDefaultCameraError`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 1, dynamic: 1, tests: 5)
- Cross-package callers: `coraplex/src/coraplex/locations/locations.py:173 (VisibilityLocation.costmap)`, `coraplex/src/coraplex/perception.py:119 (PerceptionQuery.from_world)`, `coraplex/src/coraplex/robot_plans/mixins.py:89 (HasCameraParameter.pointed_camera)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:1471 (AbstractRobot.validate)`
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1327 (test_search_action)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1552 (test_look_at_points_the_default_camera)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1563 (test_look_at_points_along_the_optical_viewing_direction)`, `test/coraplex_test/test_transporting.py:1130 (test_facing_and_looking_at_a_target_turns_the_base_and_the_camera_towards_it)`, `test/semantic_digital_twin_test/test_robots/test_world_pr2.py:416 (test_pr2_semantic_annotation)`

#### `AbstractRobot._setup_collision_rules`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:L1709-L1712`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py#L1709-L1712) (4 LOC)

```python
@abstractmethod
def _setup_collision_rules(self) -> None
```

**Explanation:** Sets up collision rules for the robot.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.robots.armar7.Armar7._setup_collision_rules`, `semantic_digital_twin.robots.daisy.DAiSy._setup_collision_rules`, `semantic_digital_twin.robots.garmi.Garmi._setup_collision_rules`, `semantic_digital_twin.robots.hsrb.HSRB._setup_collision_rules`, `semantic_digital_twin.robots.icub3.ICub3._setup_collision_rules`, `semantic_digital_twin.robots.justin.Justin._setup_collision_rules`, `semantic_digital_twin.robots.minimal_robot.MinimalRobot._setup_collision_rules`, `semantic_digital_twin.robots.mmp_dresden.MMPDresden._setup_collision_rules` (+6 more)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:1413 (AbstractRobot.from_branch_in_world)`
