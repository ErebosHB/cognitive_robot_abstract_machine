[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.adapters.multi_sim`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py) (5103 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 95 classes, 1 top-level functions, 181 total functions/methods (174 active, 2 test-only, 5 unreferenced)

## Overview

Core physics-simulator bridge (5,100+ LOC) providing `MultiSim`/`MujocoSim`, `MultiSimBuilder`/`MujocoBuilder`, entity converters, dynamic spawners, `MujocoSynchronizer` bidirectional state sync, and `MujocoSimulationSnapshot` capture/restore; actively used by `coraplex`, `cramph`, and `experiments`.

> **Module docstring:** Conversion of worlds into MultiSim simulations, with their cameras, lights and MuJoCo
properties.

## Contents

- **Top-Level Functions:** [`cas_pose_to_list`](#cas_pose_to_list)
- **Classes:** [`MujocoElementType`](#class-mujocoelementtype) (0 methods), [`MujocoActuatorProperty`](#class-mujocoactuatorproperty) (0 methods), [`MujocoContactDimensionality`](#class-mujococontactdimensionality) (2 methods), [`GeomVisibilityAndCollisionType`](#class-geomvisibilityandcollisiontype) (0 methods), [`MultiSimCamera`](#class-multisimcamera) (0 methods), [`MultiSimLight`](#class-multisimlight) (0 methods), [`InertialConverter`](#class-inertialconverter) (2 methods), [`EntityConverter`](#class-entityconverter) (3 methods), [`KinematicStructureEntityConverter`](#class-kinematicstructureentityconverter) (1 methods), [`BodyConverter`](#class-bodyconverter) (1 methods), [`RegionConverter`](#class-regionconverter) (0 methods), [`ShapeConverter`](#class-shapeconverter) (1 methods), [`BoxConverter`](#class-boxconverter) (0 methods), [`SphereConverter`](#class-sphereconverter) (0 methods), [`CylinderConverter`](#class-cylinderconverter) (0 methods), [`MeshConverter`](#class-meshconverter) (0 methods), [`ConnectionConverter`](#class-connectionconverter) (1 methods), [`Connection1DOFConverter`](#class-connection1dofconverter) (1 methods), [`ConnectionScrewAxisConverter`](#class-connectionscrewaxisconverter) (1 methods), [`Connection6DOFConverter`](#class-connection6dofconverter) (1 methods), [`ActuatorConverter`](#class-actuatorconverter) (1 methods), [`CameraConverter`](#class-cameraconverter) (1 methods), [`LightConverter`](#class-lightconverter) (1 methods), [`MujocoActuator`](#class-mujocoactuator) (2 methods), [`MujocoCamera`](#class-mujococamera) (2 methods), [`MujocoLight`](#class-mujocolight) (0 methods), [`MujocoEnumJSONKey`](#class-mujocoenumjsonkey) (0 methods), [`MujocoEnumJSONSerializer`](#class-mujocoenumjsonserializer) (3 methods), [`MujocoEquality`](#class-mujocoequality) (0 methods), [`MujocoTendon`](#class-mujocotendon) (0 methods), [`ContactCategories`](#class-contactcategories) (0 methods), [`MujocoGeom`](#class-mujocogeom) (0 methods), [`MujocoJoint`](#class-mujocojoint) (0 methods), [`MujocoBody`](#class-mujocobody) (0 methods), [`MujocoConverter`](#class-mujococonverter) (0 methods), [`MujocoKinematicStructureEntityConverter`](#class-mujocokinematicstructureentityconverter) (0 methods), [`MujocoBodyConverter`](#class-mujocobodyconverter) (1 methods), [`MujocoRegionConverter`](#class-mujocoregionconverter) (1 methods), [`MujocoGeomConverter`](#class-mujocogeomconverter) (1 methods), [`MujocoBoxConverter`](#class-mujocoboxconverter) (1 methods), [`MujocoSphereConverter`](#class-mujocosphereconverter) (1 methods), [`MujocoCylinderConverter`](#class-mujococylinderconverter) (1 methods), [`MujocoMeshConverter`](#class-mujocomeshconverter) (2 methods), [`MujocoJointConverter`](#class-mujocojointconverter) (1 methods), [`Mujoco1DOFJointConverter`](#class-mujoco1dofjointconverter) (0 methods), [`MujocoScrewAxisJointConverter`](#class-mujocoscrewaxisjointconverter) (1 methods), [`Mujoco6DOFJointConverter`](#class-mujoco6dofjointconverter) (0 methods), [`SimulatorElementNames`](#class-simulatorelementnames) (1 methods), [`SimulatorModelNames`](#class-simulatormodelnames) (1 methods), [`MujocoConnectionJoints`](#class-mujococonnectionjoints) (8 methods), [`MujocoSingleJoint`](#class-mujocosinglejoint) (4 methods), [`MujocoConnectionJoint`](#class-mujococonnectionjoint) (0 methods), [`MujocoFreeJoint`](#class-mujocofreejoint) (1 methods), [`MujocoNoJoint`](#class-mujoconojoint) (3 methods), [`MujocoFixedConnectionJoints`](#class-mujocofixedconnectionjoints) (0 methods), [`DriveAxis`](#class-driveaxis) (0 methods), [`MujocoWheeledDriveJoints`](#class-mujocowheeleddrivejoints) (11 methods), [`MujocoOmniDriveJoints`](#class-mujocoomnidrivejoints) (3 methods), [`MujocoDifferentialDriveJoints`](#class-mujocodifferentialdrivejoints) (7 methods), [`MujocoActuatorConverter`](#class-mujocoactuatorconverter) (0 methods), [`MujocoGeneralActuatorConverter`](#class-mujocogeneralactuatorconverter) (1 methods), [`MujocoPositionServoConverter`](#class-mujocopositionservoconverter) (1 methods), [`MujocoVelocityServoConverter`](#class-mujocovelocityservoconverter) (1 methods), [`MujocoCameraConverter`](#class-mujococameraconverter) (1 methods), [`MujocoLightConverter`](#class-mujocolightconverter) (1 methods), [`MultiSimBuilder`](#class-multisimbuilder) (14 methods), [`WavefrontCopy`](#class-wavefrontcopy) (0 methods), [`MujocoBuilder`](#class-mujocobuilder) (27 methods), [`EntitySpawner`](#class-entityspawner) (2 methods), [`KinematicStructureEntitySpawner`](#class-kinematicstructureentityspawner) (4 methods), [`BodySpawner`](#class-bodyspawner) (1 methods), [`RegionSpawner`](#class-regionspawner) (1 methods), [`ConnectionSpawner`](#class-connectionspawner) (2 methods), [`FixedConnectionSpawner`](#class-fixedconnectionspawner) (0 methods), [`Connection1DOFSpawner`](#class-connection1dofspawner) (0 methods), [`ConnectionScrewAxisSpawner`](#class-connectionscrewaxisspawner) (0 methods), [`Connection6DOFSpawner`](#class-connection6dofspawner) (0 methods), [`ActuatorSpawner`](#class-actuatorspawner) (2 methods), [`MujocoEntitySpawner`](#class-mujocoentityspawner) (1 methods), [`MujocoKinematicStructureEntitySpawner`](#class-mujocokinematicstructureentityspawner) (2 methods), [`MujocoBodySpawner`](#class-mujocobodyspawner) (0 methods), [`MujocoRegionSpawner`](#class-mujocoregionspawner) (0 methods), [`MujocoConnectionSpawner`](#class-mujococonnectionspawner) (1 methods), [`MujocoFixedConnectionSpawner`](#class-mujocofixedconnectionspawner) (1 methods), [`MujocoScrewAxisJointSpawner`](#class-mujocoscrewaxisjointspawner) (0 methods), [`MujocoFreejointSpawner`](#class-mujocofreejointspawner) (1 methods), [`MujocoActuatorSpawner`](#class-mujocoactuatorspawner) (1 methods), [`_MultiSimStateCallback`](#class-_multisimstatecallback) (1 methods), [`MultiSimSynchronizer`](#class-multisimsynchronizer) (4 methods), [`JointBackedConnection`](#class-jointbackedconnection) (0 methods), [`MujocoServoCommands`](#class-mujocoservocommands) (0 methods), [`MujocoSynchronizer`](#class-mujocosynchronizer) (25 methods), [`MultiSim`](#class-multisim) (7 methods), [`MujocoSimulationSnapshot`](#class-mujocosimulationsnapshot) (0 methods), [`MujocoSim`](#class-mujocosim) (5 methods)

## Top-Level Functions

### `cas_pose_to_list`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L119-L133`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L119-L133) (15 LOC)

```python
def cas_pose_to_list(pose: HomogeneousTransformationMatrix) -> list[float]
```

**Explanation:** Converts a CAS TransformationMatrix to a list of 7 floats (position + quaternion).

**Parameters:**
- `pose`: `HomogeneousTransformationMatrix` — The CAS TransformationMatrix to convert.

**Returns:** `list[float]` — A list of 7 floats ([px, py, pz, qw, qx, qy, qz]) representing the position and quaternion.

**Implementation Details:**
- Key calls: `Rotation.from_matrix(rotation_matrix).as_quat`, `Rotation.from_matrix`, `QuaternionConversionError`, `str`, `pose.evaluate`
- Raises: `QuaternionConversionError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:606 (ShapeConverter._convert)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:795 (ConnectionScrewAxisConverter._convert)`

## Classes

### Class `MujocoElementType`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L136-L160`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L136-L160) | **Bases:** `StrEnum` | **Class references:** 6 prod, 0 test

A kind of element of a MuJoCo model that an entity of the world is added to a running
simulation as.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MujocoActuatorProperty`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L163-L176`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L163-L176) | **Bases:** `StrEnum` | **Class references:** 8 prod, 0 test

A property of a MuJoCo actuator that says what the actuator drives.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MujocoContactDimensionality`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L179-L240`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L179-L240) | **Bases:** `IntEnum` | **Class references:** 3 prod, 2 test

The dimensions MuJoCo resolves a contact in, its `condim`, which decide which
friction coefficients of the contact act. MuJoCo resolves a contact in
`SLIDING` unless told otherwise, and in the more dimensions of its two geoms.

For more information, see:
https://mujoco.readthedocs.io/en/stable/modeling.html#contact

#### `MujocoContactDimensionality.from_friction`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L212-L224`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L212-L224) (13 LOC)

```python
@classmethod
def from_friction(cls, *, friction: ContactFriction) -> MujocoContactDimensionality
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `friction`: `ContactFriction` — The friction a geom offers.

**Returns:** `MujocoContactDimensionality` — The fewest dimensions in which every coefficient of `friction` that is not zero acts.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2981 (MujocoBuilder._build_shape)`

#### `MujocoContactDimensionality.acting_friction`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L226-L240`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L226-L240) (15 LOC)

```python
def acting_friction(self, *, friction: ContactFriction) -> ContactFriction
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `friction`: `ContactFriction` — The coefficients a geom declares.

**Returns:** `ContactFriction` — The coefficients of `friction` that act in these dimensions, the others zero.

**Implementation Details:**
- Key calls: `ContactFriction`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py:296 (MJCFParser._apply_geoms_to_body)`

### Class `GeomVisibilityAndCollisionType`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L243-L284`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L243-L284) | **Bases:** `IntEnum` | **Class references:** 10 prod, 0 test

Enumeration of geometric visibility and collision attributes.

- Use VISIBLE_AND_COLLIDABLE_1 or VISIBLE_AND_COLLIDABLE_2 for geometries that should be both visible and collidable. These two values are equivalent and can be used for grouping.
- Use ONLY_VISIBLE for geometries that are visible but not collidable (URDF: <visual>).
- Use ONLY_COLLIDABLE for geometries that are collidable but not visible (URDF: <collision>).
- UNDEFINED_1 and UNDEFINED_2 are placeholders used only when parsing from MuJoCo, and are treated as invisible by default.

For more information, see:
https://mujoco.readthedocs.io/en/stable/XMLreference.html#body-geom

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MultiSimCamera`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L288-L301`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L288-L301) | **Bases:** `SimulatorAdditionalProperty` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 6 prod, 0 test

Additional property representing a camera in MultiSim.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `str` | `''` | The name of the camera. |
| `body` | `Body \| None` | `None` | The body the camera is attached to. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MultiSimLight`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L305-L318`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L305-L318) | **Bases:** `SimulatorAdditionalProperty` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 6 prod, 0 test

Additional property representing a light in MultiSim.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `str` | `''` | The name of the light. |
| `body` | `Body \| None` | `None` | The body the light is attached to. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `InertialConverter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L322-L374`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L322-L374) | **Decorators:** `@dataclass` | **Class references:** 0 prod, 0 test

A converter to convert inertia representations to diagonal form and update the inertia quaternion accordingly.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `mass` | `float` | *(required)* | The mass of the body. |
| `inertia_pos` | `Point3` | *(required)* | The position of the inertia frame relative to the body frame [x, y, z]. |
| `inertia_quat` | `Quaternion` | *(required)* | The orientation of the inertia frame relative to the body frame as a quaternion [qw, qx, qy, qz]. |
| `diagonal_inertia` | `list[float]` | *(required)* | The diagonal inertia tensor in the form [Ixx, Iyy, Izz]. |

#### `InertialConverter.__post_init__`

- **Kind:** `dunder` | **Usage:** ⚫ Inactive Hook (Unreferenced Class) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L347-L352`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L347-L352) (6 LOC)

```python
def __post_init__(self)
```

**Explanation:** Validates `InertialConverter` fields upon initialization via assertions ensuring `mass > 0`, `diagonal_inertia` has length 3, and all diagonal inertia components are non-negative.

**Implementation Details:**
- Key calls: `all`, `len`

**Usage & Call Sites:**
- Status: **⚫ Inactive Hook (Unreferenced Class)** — Protocol/framework hook on a class with no static production references (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `InertialConverter._update_quaternion`

- **Kind:** `staticmethod` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L355-L374`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L355-L374) (20 LOC)

```python
@staticmethod
def _update_quaternion(quat: numpy.ndarray, eigenvectors: numpy.ndarray) -> Quaternion
```

**Explanation:** Updates the inertia quaternion based on the eigenvectors of the inertia matrix.

**Parameters:**
- `quat`: `numpy.ndarray` — The original inertia quaternion [qw, qx, qy, qz].
- `eigenvectors`: `numpy.ndarray` — The eigenvectors of the inertia matrix.

**Returns:** `Quaternion` — The updated inertia quaternion [qw, qx, qy, qz].

**Implementation Details:**
- Key calls: `Quaternion`, `(R_orig * R_diag).as_quat`, `Rotation.from_matrix`, `Rotation.from_quat`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `EntityConverter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L378-L445`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L378-L445) | **Bases:** `ABC` | **Decorators:** `@dataclass` | **Class references:** 15 prod, 0 test

A converter to convert an entity object (WorldEntity, Shape, Connection) to a dictionary of properties for Multiverse simulator.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `entity_type` | `ClassVar[type[Any]]` | `Any` | The type of the entity to convert. |
| `name_str` | `str` | `'name'` | The key for the name property in the output dictionary. |

#### `EntityConverter.convert`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L394-L411`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L394-L411) (18 LOC)

```python
@classmethod
def convert(cls, entity: entity_type, **kwargs) -> dict[str, Any]
```

**Explanation:** Converts an entity object to a dictionary of properties for Multiverse simulator.

**Parameters:**
- `entity`: `entity_type` — The object to convert.
- `**kwargs`

**Returns:** `dict[str, Any]` — A dictionary of properties.

**Implementation Details:**
- Key calls: `NotImplementedError`, `type`, `recursive_subclasses`, `inspect.isabstract`, `subclass()._convert`, `subclass`, `subclass()._post_convert`
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (10 sites) (cross-pkg: 0, intra-pkg: 10, dynamic: 0, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2021 (MujocoSingleJoint.build)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2958 (MujocoBuilder._build_shape)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:3326 (MujocoBuilder._add_actuator)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:3377 (MujocoBuilder._build_camera)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:3394 (MujocoBuilder._build_light)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:3421 (MujocoBuilder._build_mujoco_body)` (+4 more)
- Test references: `test/semantic_digital_twin_test/test_adapters/test_entity_converter_naming.py:22 (test_mujoco_camera_converter_honors_a_given_string_name)`, `test/semantic_digital_twin_test/test_adapters/test_entity_converter_naming.py:31 (test_mujoco_camera_converter_falls_back_to_an_id_based_name_when_unnamed)`

#### `EntityConverter._convert`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L413-L428`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L413-L428) (16 LOC)

```python
def _convert(self, *, entity: entity_type, **kwargs: Any) -> dict[str, Any]
```

**Explanation:** The actual conversion method to be implemented by subclasses.

**Parameters:**
- `entity`: `entity_type` — The object to convert.
- `**kwargs`: `Any`

**Returns:** `dict[str, Any]` — A dictionary of properties, by default containing the name.

**Implementation Details:**
- Key calls: `hasattr`, `isinstance`, `type(entity).__name__.lower`, `type`, `id`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 1, tests: 0)
- Overridden by: `semantic_digital_twin.adapters.multi_sim.KinematicStructureEntityConverter._convert`, `semantic_digital_twin.adapters.multi_sim.BodyConverter._convert`, `semantic_digital_twin.adapters.multi_sim.ShapeConverter._convert`, `semantic_digital_twin.adapters.multi_sim.ConnectionConverter._convert`, `semantic_digital_twin.adapters.multi_sim.Connection1DOFConverter._convert`, `semantic_digital_twin.adapters.multi_sim.ConnectionScrewAxisConverter._convert`, `semantic_digital_twin.adapters.multi_sim.Connection6DOFConverter._convert`, `semantic_digital_twin.adapters.multi_sim.ActuatorConverter._convert` (+2 more)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:469 (KinematicStructureEntityConverter._convert)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:605 (ShapeConverter._convert)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:684 (ConnectionConverter._convert)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:847 (ActuatorConverter._convert)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:870 (CameraConverter._convert)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:893 (LightConverter._convert)`

#### `EntityConverter._post_convert`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L431-L445`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L431-L445) (15 LOC)

```python
@abstractmethod
def _post_convert(self, *, entity: entity_type, entity_props: dict[str, Any], **kwargs: Any) -> dict[str, Any]
```

**Explanation:** Post-processes the converted entity properties. This method can be overridden by subclasses to update the properties after conversion.

**Parameters:**
- `entity`: `entity_type` — The object that was converted.
- `entity_props`: `dict[str, Any]` — The dictionary of properties that was converted.
- `**kwargs`: `Any`

**Returns:** `dict[str, Any]` — The updated dictionary of properties.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `semantic_digital_twin.adapters.multi_sim.MujocoBodyConverter._post_convert`, `semantic_digital_twin.adapters.multi_sim.MujocoRegionConverter._post_convert`, `semantic_digital_twin.adapters.multi_sim.MujocoGeomConverter._post_convert`, `semantic_digital_twin.adapters.multi_sim.MujocoBoxConverter._post_convert`, `semantic_digital_twin.adapters.multi_sim.MujocoSphereConverter._post_convert`, `semantic_digital_twin.adapters.multi_sim.MujocoCylinderConverter._post_convert`, `semantic_digital_twin.adapters.multi_sim.MujocoMeshConverter._post_convert`, `semantic_digital_twin.adapters.multi_sim.MujocoJointConverter._post_convert` (+6 more)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:408 (EntityConverter.convert)`

### Class `KinematicStructureEntityConverter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L449-L491`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L449-L491) | **Bases:** `EntityConverter`, `ABC` | **Decorators:** `@dataclass` | **Class references:** 4 prod, 0 test

Converts a KinematicStructureEntity object to a dictionary of body properties for Multiverse simulator.
For inheriting classes, the following string attributes must be defined:
- pos_str: The key for the position property in the output dictionary.
- quat_str: The key for the quaternion property in the output dictionary.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `entity_type` | `ClassVar[type[KinematicStructureEntity]]` | `KinematicStructureEntity` |  |
| `pos_str` | `str` | `'pos'` |  |
| `quat_str` | `str` | `'quat'` |  |

#### `KinematicStructureEntityConverter._convert`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L461-L491`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L461-L491) (31 LOC)

```python
def _convert(self, *, entity: entity_type, **kwargs: Any) -> dict[str, Any]
```

**Explanation:** Converts a `KinematicStructureEntity` into a Multiverse/MuJoCo body property dictionary containing its static reference pose. It evaluates `entity.parent_connection.reference_origin_as_position_quaternion()` (excluding the variable joint motion) and stores the translation under `self.pos_str` and scalar-first `[qw, qx, qy, qz]` quaternion under `self.quat_str`.

**Contract (Docstring):** Converts a KinematicStructureEntity object to a dictionary of body properties for Multiverse simulator.

**Parameters:**
- `entity`: `entity_type` — The KinematicStructureEntity object to convert.
- `**kwargs`: `Any`

**Returns:** `dict[str, Any]` — A dictionary of body properties, by default containing position and quaternion.

**Implementation Details:**
- Key calls: `kinematic_structure_entity_props.update`, `entity.parent_connection.reference_origin_as_position_quaternion().evaluate`, `entity.parent_connection.reference_origin_as_position_quaternion`, `EntityConverter._convert`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.adapters.multi_sim.EntityConverter._convert`
- Overridden by: `semantic_digital_twin.adapters.multi_sim.BodyConverter._convert`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:534 (BodyConverter._convert)`

### Class `BodyConverter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L495-L557`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L495-L557) | **Bases:** `KinematicStructureEntityConverter`, `ABC` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

Converts a Body object to a dictionary of body properties for Multiverse simulator.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `entity_type` | `ClassVar[type[WorldEntity]]` | `Body` | The type of the entity to convert. |
| `mass_str` | `str` | `'mass'` | The key for the mass property in the output dictionary. |
| `inertia_pos_str` | `str` | `'inertia_pos'` | The key for the inertia position property in the output dictionary. |
| `inertia_quat_str` | `str` | `'inertia_quat'` | The key for the inertia quaternion property in the output dictionary. |
| `diagonal_inertia_str` | `str` | `'diagonal_inertia'` | The key for the diagonal inertia tensor property in the output dictionary. |

#### `BodyConverter._convert`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L527-L557`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L527-L557) (31 LOC)

```python
def _convert(self, *, entity: Body, **kwargs: Any) -> dict[str, Any]
```

**Explanation:** Extends `KinematicStructureEntityConverter._convert` for `Body` entities by adding inertial properties when `entity.inertial` is present. It diagonalizes the inertia tensor via `to_principal_moments_and_axes()`, converts the principal axes quaternion from `(x, y, z, w)` to scalar-first `(w, x, y, z)`, and populates mass, center of mass, inertia quaternion, and diagonal inertia keys.

**Contract (Docstring):** Converts a Body object to a dictionary of body properties for Multiverse simulator.

**Parameters:**
- `entity`: `Body` — The Body object to convert.
- `**kwargs`: `Any`

**Returns:** `dict[str, Any]` — A dictionary of body properties, including additional mass and inertia properties.

**Implementation Details:**
- Key calls: `inertial.center_of_mass.to_np`, `inertia.to_principal_moments_and_axes`, `principal_axes.to_rotation_matrix().quaternion.to_np`, `principal_axes.to_rotation_matrix`, `body_props.update`, `KinematicStructureEntityConverter._convert`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.adapters.multi_sim.KinematicStructureEntityConverter._convert`, `semantic_digital_twin.adapters.multi_sim.EntityConverter._convert`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:407 (EntityConverter.convert)`

### Class `RegionConverter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L561-L569`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L561-L569) | **Bases:** `KinematicStructureEntityConverter`, `ABC` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

Converts a Region object to a dictionary of region properties for Multiverse simulator.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `entity_type` | `ClassVar[type[WorldEntity]]` | `Region` | The type of the entity to convert. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ShapeConverter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L573-L627`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L573-L627) | **Bases:** `EntityConverter`, `ABC` | **Decorators:** `@dataclass` | **Class references:** 5 prod, 0 test

Converts a Shape object to a dictionary of shape properties for Multiverse simulator.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `entity_type` | `ClassVar[type[Shape]]` | `Shape` | The type of the entity to convert. |
| `pos_str` | `str` | `'pos'` | The key for the shape position property in the output dictionary. |
| `quat_str` | `str` | `'quat'` | The key for the shape quaternion property in the output dictionary. |
| `rgba_str` | `str` | `'rgba'` | The key for the shape RGBA color property in the output dictionary. |

#### `ShapeConverter._convert`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L598-L627`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L598-L627) (30 LOC)

```python
def _convert(self, *, entity: Shape, **kwargs: Any) -> dict[str, Any]
```

**Explanation:** Converts a `Shape` into a Multiverse/MuJoCo geom property dictionary containing its origin position, scalar-first quaternion (`cas_pose_to_list`), and RGBA color list. If `entity.texture` is set, it also attaches `texture_file_path`, `texture_repeat`, and `texture_uniform` for downstream material registration.

**Contract (Docstring):** Converts a Shape object to a dictionary of shape properties for Multiverse simulator.

**Parameters:**
- `entity`: `Shape` — The Shape object to convert.
- `**kwargs`: `Any`

**Returns:** `dict[str, Any]` — A dictionary of shape properties, by default containing position, quaternion, and RGBA color.

**Implementation Details:**
- Key calls: `geom_props.update`, `cas_pose_to_list`, `EntityConverter._convert`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.adapters.multi_sim.EntityConverter._convert`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:407 (EntityConverter.convert)`

### Class `BoxConverter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L631-L636`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L631-L636) | **Bases:** `ShapeConverter`, `ABC` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

Converts a Box object to a dictionary of box properties for Multiverse simulator.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `entity_type` | `ClassVar[type[Box]]` | `Box` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SphereConverter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L640-L645`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L640-L645) | **Bases:** `ShapeConverter`, `ABC` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

Converts a Sphere object to a dictionary of sphere properties for Multiverse simulator.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `entity_type` | `ClassVar[type[Sphere]]` | `Sphere` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `CylinderConverter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L649-L654`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L649-L654) | **Bases:** `ShapeConverter`, `ABC` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

Converts a Cylinder object to a dictionary of cylinder properties for Multiverse simulator.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `entity_type` | `ClassVar[type[Cylinder]]` | `Cylinder` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MeshConverter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L658-L663`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L658-L663) | **Bases:** `ShapeConverter`, `ABC` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

Converts a Mesh object to a dictionary of mesh properties for Multiverse simulator.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `entity_type` | `ClassVar[type[Mesh]]` | `Mesh` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ConnectionConverter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L667-L684`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L667-L684) | **Bases:** `EntityConverter`, `ABC` | **Decorators:** `@dataclass` | **Class references:** 5 prod, 0 test

Converts a Connection object to a dictionary of joint properties for Multiverse simulator.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `entity_type` | `ClassVar[type[Connection]]` | `Connection` | The type of the entity to convert. |

#### `ConnectionConverter._convert`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L677-L684`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L677-L684) (8 LOC)

```python
def _convert(self, *, entity: Connection, **kwargs: Any) -> dict[str, Any]
```

**Explanation:** Converts a Connection object to a dictionary of joint properties for Multiverse simulator.

**Parameters:**
- `entity`: `Connection` — The Connection object to convert.
- `**kwargs`: `Any`

**Returns:** `dict[str, Any]` — A dictionary of joint properties.

**Implementation Details:**
- Key calls: `EntityConverter._convert`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.adapters.multi_sim.EntityConverter._convert`
- Overridden by: `semantic_digital_twin.adapters.multi_sim.Connection1DOFConverter._convert`, `semantic_digital_twin.adapters.multi_sim.ConnectionScrewAxisConverter._convert`, `semantic_digital_twin.adapters.multi_sim.Connection6DOFConverter._convert`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:742 (Connection1DOFConverter._convert)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:824 (Connection6DOFConverter._convert)`

### Class `Connection1DOFConverter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L688-L766`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L688-L766) | **Bases:** `ConnectionConverter`, `ABC` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

Converts an ActiveConnection1DOF object to a dictionary of joint properties for Multiverse simulator.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `entity_type` | `ClassVar[type[ActiveConnection1DOF]]` | `ActiveConnection1DOF` | The type of the entity to convert. |
| `axis_str` | `str` | `'axis'` | The key for the joint axis property in the output dictionary. |
| `range_str` | `str` | `'range'` | The key for the joint range property in the output dictionary. |
| `pos_str` | `str` | `'pos'` | The key for the joint position property in the output dictionary. |
| `quat_str` | `str` | `'quat'` | The key for the joint quaternion property in the output dictionary. |
| `armature_str` | `str` | `'armature'` | The key for the joint armature property in the output dictionary. |
| `dry_friction_str` | `str` | `'dry_friction'` | The key for the joint dry friction property in the output dictionary. |
| `damping_str` | `str` | `'damping'` | The key for the joint damping property in the output dictionary. |

#### `Connection1DOFConverter._convert`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L733-L766`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L733-L766) (34 LOC)

```python
def _convert(self, *, entity: ActiveConnection1DOF, **kwargs: Any) -> dict[str, Any]
```

**Explanation:** Converts an `ActiveConnection1DOF` into a simulator joint property dictionary with position range, armature, dry friction, and damping. It reads `entity.dof.limits` (which accounts for mimic multiplier/sign, falling back to `[0, 0]` if unbounded) and emits an `equality_joint` polynomial specification (`[offset, multiplier, 0, 0, 0]`) whenever the connection mimics a differently named `DegreeOfFreedom`.

**Contract (Docstring):** Converts an ActiveConnection1DOF object to a dictionary of joint properties for Multiverse simulator.

**Parameters:**
- `entity`: `ActiveConnection1DOF` — The ActiveConnection1DOF object to convert.
- `**kwargs`: `Any`

**Returns:** `dict[str, Any]` — A dictionary of joint properties, including additional range, armature, dry friction, and damping properties.

**Implementation Details:**
- Key calls: `joint_props.update`, `any`, `len`, `list`, `ConnectionConverter._convert`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.adapters.multi_sim.ConnectionConverter._convert`, `semantic_digital_twin.adapters.multi_sim.EntityConverter._convert`
- Overridden by: `semantic_digital_twin.adapters.multi_sim.ConnectionScrewAxisConverter._convert`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:787 (ConnectionScrewAxisConverter._convert)`

### Class `ConnectionScrewAxisConverter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L770-L803`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L770-L803) | **Bases:** `Connection1DOFConverter`, `ABC` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

Converts a ScrewAxisConnection object to a dictionary of joint properties for
Multiverse simulator.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `entity_type` | `ClassVar[type[ScrewAxisConnection]]` | `ScrewAxisConnection` | The type of the entity to convert. |

#### `ConnectionScrewAxisConverter._convert`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L781-L803`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L781-L803) (23 LOC)

```python
def _convert(self, *, entity: ScrewAxisConnection, **kwargs: Any) -> dict[str, Any]
```

**Explanation (Inherited from `semantic_digital_twin.adapters.multi_sim.Connection1DOFConverter._convert`):** Converts an ActiveConnection1DOF object to a dictionary of joint properties for Multiverse simulator.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `entity`: `ScrewAxisConnection` — The screw axis connection to convert.
- `**kwargs`: `Any`

**Returns:** `dict[str, Any]` — The joint properties of `Connection1DOFConverter`, and the joint's position, orientation and axis in the child's frame.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `joint_props.update`, `entity.screw_axis.unit_direction.to_np().tolist`, `entity.screw_axis.unit_direction.to_np`, `cas_pose_to_list`, `entity.connection_T_child_expression.inverse`, `super()._convert`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.adapters.multi_sim.Connection1DOFConverter._convert`, `semantic_digital_twin.adapters.multi_sim.ConnectionConverter._convert`, `semantic_digital_twin.adapters.multi_sim.EntityConverter._convert`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:407 (EntityConverter.convert)`

### Class `Connection6DOFConverter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L807-L826`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L807-L826) | **Bases:** `ConnectionConverter`, `ABC` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

Converts a Connection6DoF object to a dictionary of 6DoF joint properties for Multiverse simulator.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `entity_type` | `ClassVar[type[Connection6DoF]]` | `Connection6DoF` | The type of the entity to convert. |

#### `Connection6DOFConverter._convert`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L817-L826`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L817-L826) (10 LOC)

```python
def _convert(self, *, entity: Connection6DoF, **kwargs: Any) -> dict[str, Any]
```

**Explanation:** Converts a Connection6DoF object to a dictionary of joint properties for Multiverse simulator.

**Parameters:**
- `entity`: `Connection6DoF` — The Connection6DoF object to convert.
- `**kwargs`: `Any`

**Returns:** `dict[str, Any]` — A dictionary of joint properties.

**Implementation Details:**
- Key calls: `len`, `ConnectionConverter._convert`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.adapters.multi_sim.ConnectionConverter._convert`, `semantic_digital_twin.adapters.multi_sim.EntityConverter._convert`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:407 (EntityConverter.convert)`

### Class `ActuatorConverter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L830-L849`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L830-L849) | **Bases:** `EntityConverter`, `ABC` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

Converts an Actuator object to a dictionary of actuator properties for Multiverse simulator.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `entity_type` | `ClassVar[type[Actuator]]` | `Actuator` | The type of the entity to convert. |

#### `ActuatorConverter._convert`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L840-L849`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L840-L849) (10 LOC)

```python
def _convert(self, *, entity: Actuator, **kwargs: Any) -> dict[str, Any]
```

**Explanation:** Converts an Actuator object to a dictionary of joint properties for Multiverse simulator.

**Parameters:**
- `entity`: `Actuator` — The Actuator object to convert.
- `**kwargs`: `Any`

**Returns:** `dict[str, Any]` — A dictionary of actuator properties, by default containing list of DOF names.

**Implementation Details:**
- Key calls: `EntityConverter._convert`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.adapters.multi_sim.EntityConverter._convert`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:407 (EntityConverter.convert)`

### Class `CameraConverter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L853-L872`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L853-L872) | **Bases:** `EntityConverter`, `ABC` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

Converts a Camera object to a dictionary of camera properties for Multiverse simulator.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `entity_type` | `ClassVar[type[MultiSimCamera]]` | `MultiSimCamera` | The type of the entity to convert. |

#### `CameraConverter._convert`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L863-L872`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L863-L872) (10 LOC)

```python
def _convert(self, *, entity: MultiSimCamera, **kwargs: Any) -> dict[str, Any]
```

**Explanation:** Converts a Camera object to a dictionary of camera properties for Multiverse simulator.

**Parameters:**
- `entity`: `MultiSimCamera` — The Camera object to convert.
- `**kwargs`: `Any`

**Returns:** `dict[str, Any]` — A dictionary of camer properties, by default containing list of DOF names.

**Implementation Details:**
- Key calls: `EntityConverter._convert`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.adapters.multi_sim.EntityConverter._convert`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:407 (EntityConverter.convert)`

### Class `LightConverter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L876-L895`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L876-L895) | **Bases:** `EntityConverter`, `ABC` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

Converts a Light object to a dictionary of light properties for Multiverse simulator.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `entity_type` | `ClassVar[type[MultiSimLight]]` | `MultiSimLight` | The type of the entity to convert. |

#### `LightConverter._convert`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L886-L895`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L886-L895) (10 LOC)

```python
def _convert(self, *, entity: MultiSimLight, **kwargs: Any) -> dict[str, Any]
```

**Explanation:** Converts a Light object to a dictionary of light properties for Multiverse simulator.

**Parameters:**
- `entity`: `MultiSimLight` — The Light object to convert.
- `**kwargs`: `Any`

**Returns:** `dict[str, Any]` — A dictionary of light properties, by default containing the parent body's name.

**Implementation Details:**
- Key calls: `EntityConverter._convert`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.adapters.multi_sim.EntityConverter._convert`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:407 (EntityConverter.convert)`

### Class `MujocoActuator`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L899-L1071`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L899-L1071) | **Bases:** `UniqueSimulatorProperty` | **Decorators:** `@dataclass` | **Class references:** 5 prod, 6 test

Represents a MuJoCo-specific actuator in the world model.
For more information, see: https://mujoco.readthedocs.io/en/stable/XMLreference.html#actuator-general

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `activation_limited` | `mujoco.mjtLimited` | `field(default=mujoco.mjtLimited.mjLIMITED_AUTO, metadata=SimulatorAttributeName('actlimited').as_dict())` | If mujoco.mjtLimited.mjLIMITED_TRUE, the internal state (activation) associated with this actuator is automatically clamped to actrange at runtime.  If mujoco.mjtLimited.mjLIMITED_FALSE, activation clamping is disabled.  If mujoco.mjtLimited.mjLIMITED_AUTO and autolimits is set in compiler, activation clamping will automatically be set to mujoco.mjtLimited.mjLIMITED_TRUE if activation_range is defined without explicitly setting this attribute to mujoco.mjtLimited.mjLIMITED_TRUE. |
| `activation_range` | `list[float]` | `field(default_factory=lambda: [0.0, 0.0], metadata=SimulatorAttributeName('actrange').as_dict())` | Range for clamping the activation state. The first value must be no greater than the second value. |
| `control_limited` | `mujoco.mjtLimited` | `field(default=mujoco.mjtLimited.mjLIMITED_AUTO, metadata=SimulatorAttributeName('ctrllimited').as_dict())` | If mujoco.mjtLimited.mjLIMITED_TRUE, the control input to this actuator is automatically clamped to ctrl_range at runtime.  If mujoco.mjtLimited.mjLIMITED_FALSE, control input clamping is disabled.  If mujoco.mjtLimited.mjLIMITED_AUTO and autolimits is set in compiler, control clamping will automatically be set to mujoco.mjtLimited.mjLIMITED_TRUE if ctrl_range is defined without explicitly setting this attribute to mujoco.mjtLimited.mjLIMITED_TRUE. |
| `control_range` | `list[float]` | `field(default_factory=lambda: [0.0, 0.0], metadata=SimulatorAttributeName('ctrlrange').as_dict())` | The range of the control input. |
| `force_limited` | `mujoco.mjtLimited` | `field(default=mujoco.mjtLimited.mjLIMITED_AUTO, metadata=SimulatorAttributeName('forcelimited').as_dict())` | If mujoco.mjtLimited.mjLIMITED_TRUE, the force output of this actuator is automatically clamped to force_range at runtime.  If mujoco.mjtLimited.mjLIMITED_FALSE, force clamping is disabled.  If mujoco.mjtLimited.mjLIMITED_AUTO and autolimits is set in compiler, force clamping will automatically be set to mujoco.mjtLimited.mjLIMITED_TRUE if force_range is defined without explicitly setting this attribute to mujoco.mjtLimited.mjLIMITED_TRUE. |
| `force_range` | `list[float]` | `field(default_factory=lambda: [0.0, 0.0], metadata=SimulatorAttributeName('forcerange').as_dict())` | Range for clamping the force output. The first value must be no greater than the second value. |
| `bias_parameters` | `list[float]` | `field(default_factory=lambda: [0.0] * 10, metadata=SimulatorAttributeName('biasprm').as_dict())` | Bias parameters. The affine bias type uses three parameters. |
| `bias_type` | `mujoco.mjtBias` | `field(default=mujoco.mjtBias.mjBIAS_NONE, metadata=SimulatorAttributeName('biastype').as_dict())` | The keywords have the following meaning: mujoco.mjtBias.mjBIAS_NONE:     bias_term = 0 mujoco.mjtBias.mjBIAS_AFFINE:   bias_term = biasprm[0] + biasprm[1]*length + biasprm[2]*velocity mujoco.mjtBias.mjBIAS_MUSCLE:   bias_term = mju_muscleBias(…) mujoco.mjtBias.mjBIAS_USER:     bias_term = mjcb_act_bias(…) |
| `dynamics_parameters` | `list[float]` | `field(default_factory=lambda: [1.0] + [0.0] * 9, metadata=SimulatorAttributeName('dynprm').as_dict())` | Activation dynamics parameters. |
| `dynamics_type` | `mujoco.mjtDyn` | `field(default=mujoco.mjtDyn.mjDYN_NONE, metadata=SimulatorAttributeName('dyntype').as_dict())` | Activation dynamics type for the actuator. The keywords have the following meaning: mujoco.mjtDyn.mjDYN_NONE:           No internal state mujoco.mjtDyn.mjDYN_INTEGRATOR:     act_dot = ctrl mujoco.mjtDyn.mjDYN_FILTER:         act_dot = (ctrl - act) / dynprm[0] mujoco.mjtDyn.mjDYN_FILTEREXACT:    Like filter but with exact integration mujoco.mjtDyn.mjDYN_MUSCLE:         act_dot = mju_muscleDynamics(…) mujoco.mjtDyn.mjDYN_USER:           act_dot = mjcb_act_dyn(…) |
| `gain_parameters` | `list[float]` | `field(default_factory=lambda: [0.0] * 10, metadata=SimulatorAttributeName('gainprm').as_dict())` | Gain parameters. |
| `gain_type` | `mujoco.mjtGain` | `field(default=mujoco.mjtGain.mjGAIN_FIXED, metadata=SimulatorAttributeName('gaintype').as_dict())` | The gain and bias together determine the output of the force generation mechanism, which is currently assumed to be affine. The keywords have the following meaning: mujoco.mjtGain.mjGAIN_FIXED:    gain_term = gainprm[0] mujoco.mjtGain.mjGAIN_AFFINE:   gain_term = gain_prm[0] + gain_prm[1]*length + gain_prm[2]*velocity mujoco.mjtGain.mjGAIN_MUSCLE:   gain_term = mju_muscleGain(…) mujoco.mjtGain.mjGAIN_USER:     gain_term = mjcb_act_gain(…) |

#### `MujocoActuator.create_servo`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L1024-L1048`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L1024-L1048) (25 LOC)

```python
@classmethod
def create_servo(cls, servo: PositionServo) -> MujocoActuator
```

**Explanation:** Constructs a `MujocoActuator` realizing a `PositionServo` as a MuJoCo PD controller (`mjDYN_NONE`, `mjGAIN_FIXED` with `gains.stiffness`, and `mjBIAS_AFFINE` with `[0, -stiffness, -damping]`). It clamps actuator force to `[-torque_limit, torque_limit]` and sets `control_range` to the driven DoF's position bounds, or disables control limiting when either bound is `None`.

**Contract (Docstring):** The MuJoCo actuator realising a position servo: a PD law with the servo's
gains, clamped to its torque limit and to the driven degree of freedom's own
position limits, if it has any.

**Parameters:**
- `servo`: `PositionServo` — The servo to realise; it drives exactly one degree of freedom.

**Returns:** `MujocoActuator` — The actuator.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2518 (MujocoPositionServoConverter._post_convert)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_mujoco_servos.py:61 (test_the_servo_actuator_is_a_pd_law_clamped_to_the_joints_range)`, `test/semantic_digital_twin_test/test_adapters/test_mujoco_servos.py:201 (test_the_servo_of_a_joint_without_position_limits_leaves_its_control_unclamped)`

#### `MujocoActuator.create_velocity_servo`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L1051-L1071`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L1051-L1071) (21 LOC)

```python
@classmethod
def create_velocity_servo(cls, servo: VelocityServo) -> MujocoActuator
```

**Explanation:** The MuJoCo actuator realising a velocity servo: a force proportional to the
difference between the commanded and the actual velocity, clamped to the
servo's torque limit. The commanded velocity itself is not clamped, since the
joint it reaches may move along other axes than the degree of freedom the
servo drives.

**Parameters:**
- `servo`: `VelocityServo` — The servo to realise; it drives exactly one degree of freedom.

**Returns:** `MujocoActuator` — The actuator.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2534 (MujocoVelocityServoConverter._post_convert)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_mujoco_servos.py:76 (test_the_velocity_servo_actuator_pushes_against_the_velocity_error)`

### Class `MujocoCamera`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L1075-L1200`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L1075-L1200) | **Bases:** `MultiSimCamera` | **Decorators:** `@dataclass` | **Class references:** 10 prod, 15 test

Additional property representing a MuJoCo camera in the world model.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `str` | `''` | Name of the camera. |
| `mode` | `mujoco.mjtCamLight` | `mujoco.mjtCamLight.mjCAMLIGHT_FIXED` | This attribute specifies how the camera position and orientation in world coordinates are computed in forward kinematics  (which in turn determine what the camera sees). |
| `orthographic` | `bool` | `False` | Whether the camera uses a perspective projection (the default) or an orthographic projection. Setting this attribute changes the semantic of the fovy attribute. |
| `fovy` | `float` | `45.0` | Vertical field-of-view of the camera. |
| `resolution` | `list[float]` | `field(default_factory=lambda: [1, 1])` | Resolution of the camera in pixels [width height]. |
| `focal_length` | `list[float]` | `field(default_factory=lambda: [0, 0])` | Focal length of the camera in length units. It is mutually exclusive with fovy. |
| `focal_pixel` | `list[float]` | `field(default_factory=lambda: [0, 0])` | Focal length of the camera in pixel units. If both focal and focalpixel are specified, the former is ignored. |
| `principal_length` | `list[float]` | `field(default_factory=lambda: [0, 0])` | Offset of the principal point of the camera with respect to the camera center in length units. It is mutually exclusive with fovy. |
| `principal_pixel` | `list[float]` | `field(default_factory=lambda: [0, 0])` | Offset of the principal point of the camera with respect to the camera center in pixel units.  If both principal and principalpixel are specified, the former is ignored. |
| `sensor_size` | `list[float]` | `field(default_factory=lambda: [0, 0])` | Size of the camera sensor in length units. It is mutually exclusive with fovy. |
| `inter_pupilary_distance` | `float` | `0.068` | Inter-pupilary distance. This attribute only has an effect during stereoscopic rendering. |
| `position` | `list[float]` | `field(default_factory=lambda: [0, 0, 0])` | Position of the camera frame. |
| `quaternion` | `list[float]` | `field(default_factory=lambda: [1, 0, 0, 0])` | Orientation of the camera frame. |

#### `MujocoCamera._look_at_rotation`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L1149-L1170`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L1149-L1170) (22 LOC)

```python
@staticmethod
def _look_at_rotation(camera_position: Point3, target_position: Point3) -> RotationMatrix
```

**Explanation:** Computes the world-frame orientation of a camera at `camera_position` looking at
`target_position`, following MuJoCo's convention (camera looks down its local -Z
axis, +Y is up).

**Parameters:**
- `camera_position`: `Point3` — The world-frame position of the camera.
- `target_position`: `Point3` — The world-frame position the camera should look at.

**Returns:** `RotationMatrix` — The camera's world-frame orientation.

**Implementation Details:**
- Key calls: `RotationMatrix.from_vectors`, `x_axis.scale`, `up_hint.cross`, `abs`, `float`, `forward.dot(up_hint).to_np().item`, `forward.dot(up_hint).to_np`, `forward.dot`, `Vector3.Y`, `Vector3.Z` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:1197 (MujocoCamera.overview_pose)`

#### `MujocoCamera.overview_pose`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L1173-L1200`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L1173-L1200) (28 LOC)

```python
@classmethod
def overview_pose(cls, bounds: numpy.ndarray, minimum_distance: float=1.0, distance_factor: float=1.5) -> HomogeneousTransformationMatrix
```

**Explanation:** Computes a diagonal world-frame `HomogeneousTransformationMatrix` that frames an axis-aligned `(2, 3)` bounding box `bounds`. It places the camera along the normalized `[1, -1, 1]` direction from the box center at `max(diagonal, minimum_distance) * distance_factor` and orients it toward the center via `_look_at_rotation`.

**Contract (Docstring):** Computes a fixed diagonal viewpoint that frames an axis-aligned bounding box.

**Parameters:**
- `bounds`: `numpy.ndarray` — A `(2, 3)` array of the scene's `[minimum, maximum]` corners.
- `minimum_distance`: `float` = `1.0` — Floor (in meters) for the camera's distance to the box center, so a box that collapses to a point still gets a sensibly framed camera.
- `distance_factor`: `float` = `1.5` — Multiplier applied to the box's bounding diagonal to place the camera.

**Returns:** `HomogeneousTransformationMatrix` — The framing camera's world-frame pose.

**Implementation Details:**
- Key calls: `HomogeneousTransformationMatrix.from_point_rotation_matrix`, `cls._look_at_rotation`, `direction.scale`, `Vector3.from_iterable`, `max`, `float`, `diagonal_vector.norm().to_np().item`, `diagonal_vector.norm().to_np`, `diagonal_vector.norm`, `Point3.from_iterable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/mujoco_video_recording.py:363 (MujocoVideoRecorder._attach_overview_camera)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_mujoco_video_recording.py:51 (test_overview_camera_pose_applies_distance_floor_for_a_degenerate_box)`, `test/semantic_digital_twin_test/test_adapters/test_mujoco_video_recording.py:60 (test_overview_camera_pose_scales_with_the_bounding_diagonal)`, `test/semantic_digital_twin_test/test_adapters/test_mujoco_video_recording.py:61 (test_overview_camera_pose_scales_with_the_bounding_diagonal)`, `test/semantic_digital_twin_test/test_adapters/test_mujoco_video_recording.py:71 (test_overview_camera_pose_looks_at_the_bounding_box_center)`

### Class `MujocoLight`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L1204-L1278`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L1204-L1278) | **Bases:** `MultiSimLight` | **Decorators:** `@dataclass` | **Class references:** 4 prod, 4 test

Additional property representing a MuJoCo light in the world model.
For more information, see: https://mujoco.readthedocs.io/en/stable/XMLreference.html#body-light

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `str` | `''` | Name of the light. |
| `mode` | `mujoco.mjtCamLight` | `mujoco.mjtCamLight.mjCAMLIGHT_FIXED` | This attribute specifies how the light position and orientation in world coordinates are computed in forward kinematics. |
| `directional` | `bool` | `False` | Whether the light is directional (parallel rays, e.g. sunlight) or a positional point/spot light. |
| `active` | `bool` | `True` | Whether the light is active. |
| `cast_shadow` | `bool` | `True` | Whether this light casts shadows. |
| `position` | `list[float]` | `field(default_factory=lambda: [0, 0, 0])` | Position of the light frame. |
| `direction` | `list[float]` | `field(default_factory=lambda: [0, 0, -1])` | Direction the light points in, relevant only for directional and spot lights. |
| `ambient` | `list[float]` | `field(default_factory=lambda: [0, 0, 0])` | Ambient color of the light, as `[r, g, b]`. |
| `diffuse` | `list[float]` | `field(default_factory=lambda: [0.7, 0.7, 0.7])` | Diffuse color of the light, as `[r, g, b]`. |
| `specular` | `list[float]` | `field(default_factory=lambda: [0.3, 0.3, 0.3])` | Specular color of the light, as `[r, g, b]`. |
| `attenuation` | `list[float]` | `field(default_factory=lambda: [1, 0, 0])` | Constant, linear, and quadratic attenuation coefficients for a positional light. |
| `cutoff` | `float` | `45.0` | Cutoff angle, in degrees, for a spot light. |
| `exponent` | `float` | `10.0` | Spotlight attenuation exponent for a spot light. |
| `bulb_radius` | `float` | `0.02` | Radius of the light's bulb, used for soft shadows. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MujocoEnumJSONKey`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L1284-L1292`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L1284-L1292) | **Bases:** `StrEnum` | **Class references:** 2 prod, 0 test

The keys of a serialized MuJoCo enum member besides its type.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MujocoEnumJSONSerializer`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L1296-L1318`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L1296-L1318) | **Bases:** `ExternalClassJSONSerializer[None]` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 0 test

Json serializer for the enums MuJoCo defines, such as `mujoco.mjtLimited`,
so that the simulator properties carrying them can be synchronized.

The enums are bound from C and share no Python base class, which is why T is set to
None and they are recognized by the module that defines them.

#### `MujocoEnumJSONSerializer.to_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L1306-L1310`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L1306-L1310) (5 LOC)

```python
@classmethod
def to_json(cls, *, instance: Any, **kwargs) -> dict[str, Any]
```

**Explanation (Inherited from `krrood.adapters.json_serializer.ExternalClassJSONSerializer.to_json`):** Convert an object to a JSON serializable dictionary.

Serializes this instance into a JSON-compatible dictionary representation.

**Parameters:**
- `instance`: `Any` — The object to convert.
- `**kwargs` — Keyword arguments to hand on to the `to_json` calls for the values the object holds.

**Returns:** `dict[str, Any]` — The JSON serializable dictionary.

**Implementation Details:**
- Key calls: `get_full_class_name`, `int`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.ExternalClassJSONSerializer.to_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.ExternalClassJSONSerializer.to_json`

#### `MujocoEnumJSONSerializer.from_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L1313-L1314`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L1313-L1314) (2 LOC)

```python
@classmethod
def from_json(cls, *, data: dict[str, Any], clazz: type, **kwargs: Any) -> Any
```

**Explanation (Inherited from `krrood.adapters.json_serializer.ExternalClassJSONSerializer.from_json`):** Create a class instance from a JSON serializable dictionary.

Deserializes and reconstructs an instance from a JSON dictionary payload.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON serializable dictionary.
- `clazz`: `type` — The class type to instantiate.
- `**kwargs`: `Any` — Additional keyword arguments for instantiation.

**Returns:** `Any` — The instantiated class object.

**Implementation Details:**
- Key calls: `clazz`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.ExternalClassJSONSerializer.from_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.ExternalClassJSONSerializer.from_json`

#### `MujocoEnumJSONSerializer.matches_generic_type`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L1317-L1318`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L1317-L1318) (2 LOC)

```python
@classmethod
def matches_generic_type(cls, *, clazz: type) -> bool
```

**Explanation (Inherited from `krrood.adapters.json_serializer.ExternalClassJSONSerializer.matches_generic_type`):** Determines if the provided class type matches the original class type.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `clazz`: `type` — The class type to compare against the original class type.

**Returns:** `bool` — A boolean value indicating whether the provided class type matches the original class type.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.ExternalClassJSONSerializer.matches_generic_type) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.ExternalClassJSONSerializer.matches_generic_type`

### Class `MujocoEquality`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L1322-L1350`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L1322-L1350) | **Bases:** `SimulatorAdditionalProperty` | **Decorators:** `@dataclass` | **Class references:** 4 prod, 0 test

Additional properties representing a MuJoCo equality constraint in the world model.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `type` | `mujoco.mjtEq` | `field(kw_only=True)` | The type of the equality constraint. |
| `object_type` | `mujoco.mjtObj` | `field(kw_only=True)` | The type of the objects being constrained. |
| `name_1` | `str` | `field(kw_only=True)` | The name of the first entity being constrained. |
| `name_2` | `str` | `field(kw_only=True)` | The name of the second entity being constrained. |
| `data` | `list[float]` | `field(kw_only=True)` | The data associated with the equality constraint. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MujocoTendon`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L1354-L1467`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L1354-L1467) | **Bases:** `SimulatorAdditionalProperty` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 9 test

Additional properties representing a MuJoCo tendon in the world model.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `str` | `''` | Name of the tendon. |
| `actuator_force_limited` | `mujoco.mjtLimited` | `mujoco.mjtLimited.mjLIMITED_AUTO` | This attribute specifies whether actuator forces acting on the tendon should be clamped. |
| `actuator_force_range` | `list[float]` | `field(default_factory=lambda: [0.0, 0.0])` | Range for clamping total actuator forces acting on this tendon. |
| `armature` | `float` | `0.0` | Inertia associated with changes in tendon length. |
| `damping` | `list[float]` | `field(default_factory=lambda: [0.0, 0.0, 0.0])` | Damping coefficient. A positive value generates a damping force (linear in velocity) acting along the tendon. |
| `frictionloss` | `float` | `0.01` | Friction loss caused by dry friction. To enable friction loss, set this attribute to a positive value. |
| `group` | `int` | `0` | Defaults class for setting unspecified attributes. |
| `limited` | `mujoco.mjtLimited` | `mujoco.mjtLimited.mjLIMITED_AUTO` | If this attribute is “true”, the length limits defined by the range attribute below are imposed by the constraint solver.  If this attribute is “auto”, and autolimits is set in compiler, length limits will be enabled if range is defined. |
| `margin` | `float` | `0.0` | The limit constraint becomes active when the absolute value of the difference between the tendon length and either limit of the specified range falls below this margin. |
| `material` | `str` | `''` | Material used to set the appearance of the tendon. |
| `range` | `list[float]` | `field(default_factory=lambda: [0.0, 0.0])` | Range of allowed tendon lengths. |
| `rgba` | `Color` | `field(default_factory=lambda: Color.from_rgba(red=0.5, green=0.5, blue=0.5, opacity=1))` | Color and transparency of the tendon. |
| `solver_impedance_friction` | `list[float]` | `field(default_factory=lambda: [0.9, 0.95, 0.001, 0.5, 2])` | Constraint solver parameters for simulating dry friction in the tendon. |
| `solver_impedance_limit` | `list[float]` | `field(default_factory=lambda: [0.9, 0.95, 0.001, 0.5, 2])` | Constraint solver parameters for simulating tendon limits. |
| `solver_reference_friction` | `list[float]` | `field(default_factory=lambda: [0.02, 1.0])` | Constraint solver parameters for simulating dry friction in the tendon. |
| `solver_reference_limit` | `list[float]` | `field(default_factory=lambda: [0.02, 1.0])` | Constraint solver parameters for simulating tendon limits. |
| `spring_length` | `list[float]` | `field(default_factory=lambda: [-1.0, -1.0])` | Spring resting position, can take either one or two values. If one value is given, it corresponds to the length of the tendon at rest. |
| `stiffness` | `list[float]` | `field(default_factory=lambda: [0.0, 0.0, 0.0])` | Stiffness coefficient. A positive value generates a spring force (linear in position) acting along the tendon. |
| `width` | `float` | `0.003` | Radius of the cross-section area of the spatial tendon, used for rendering.  Parts of the tendon that wrap around geom obstacles are rendered with reduced width. |
| `joints` | `dict[str, float]` | `field(default_factory=dict)` | This element adds a joint to the computation of the fixed tendon length. The position or angle of each included joint is multiplied by the corresponding coef value,  and added up to obtain the tendon length. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ContactCategories`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L1470-L1487`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L1470-L1487) | **Bases:** `IntFlag` | **Class references:** 7 prod, 9 test

A set of MuJoCo's 32 contact categories, one bit each.

Only the first category has a name: MuJoCo puts every geom into it by default, so by
default every geom collides with every other one. Every other bit is a category of
the model's own choosing, so a mask may hold bits beyond the named ones.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MujocoGeom`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L1491-L1517`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L1491-L1517) | **Bases:** `UniqueSimulatorProperty` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 3 prod, 7 test

An additional property declaring that a Shape is a MujocoGeom.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `contact_type` | `ContactCategories` | `field(default=ContactCategories.DEFAULT, metadata=SimulatorAttributeName('contype').as_dict())` | Which contact categories this geom offers when it presses into another geom; MuJoCo's `contype`.  A contact between geoms A and B is generated only if A offers a category B accepts or B offers one A accepts, i.e. `A.contact_type & B.contact_affinity` or `B.contact_type & A.contact_affinity` is nonzero. Clearing this mask stops the geom from initiating a contact while other geoms can still collide into it. |
| `contact_affinity` | `ContactCategories` | `field(default=ContactCategories.DEFAULT, metadata=SimulatorAttributeName('conaffinity').as_dict())` | Which contact categories this geom accepts pressing into it; MuJoCo's `conaffinity`. Clearing it makes nothing collide with the geom. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MujocoJoint`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L1521-L1536`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L1521-L1536) | **Bases:** `UniqueSimulatorProperty` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 3 prod, 4 test

An additional property declaring that a Connection is a MujocoJoint.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `stiffness` | `list[float]` | `field(default_factory=lambda: [0.0, 0.0, 0.0])` | The stiffness of the joint. |
| `actuator_force_range` | `list[float]` | `field(default_factory=lambda: [0.0, 0.0])` | Range for clamping total actuator forces acting on this joint.  It is available only for scalar joints (hinge and slider) and ignored for ball and free joints. The compiler expects the first value to be smaller than the second value. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MujocoBody`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L1540-L1548`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L1540-L1548) | **Bases:** `UniqueSimulatorProperty` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 3 prod, 11 test

Additional properties representing a MuJoCo body in the world model.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `motion_capture` | `bool` | `False` | If True, the body is treated as a motion capture body. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MujocoConverter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L1552-L1552`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L1552-L1552) | **Bases:** `EntityConverter`, `ABC` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 0 test

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MujocoKinematicStructureEntityConverter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L1556-L1560`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L1556-L1560) | **Bases:** `MujocoConverter`, `KinematicStructureEntityConverter`, `ABC` | **Decorators:** `@dataclass` | **Class references:** 4 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `pos_str` | `str` | `'pos'` |  |
| `quat_str` | `str` | `'quat'` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MujocoBodyConverter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L1564-L1577`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L1564-L1577) | **Bases:** `MujocoKinematicStructureEntityConverter`, `BodyConverter` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 0 test

Converts a body to the properties of a MuJoCo body.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `mass_str` | `str` | `'mass'` |  |
| `inertia_pos_str` | `str` | `'ipos'` |  |
| `inertia_quat_str` | `str` | `'iquat'` |  |
| `diagonal_inertia_str` | `str` | `'inertia'` |  |

#### `MujocoBodyConverter._post_convert`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L1574-L1577`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L1574-L1577) (4 LOC)

```python
def _post_convert(self, *, entity: Body, entity_props: dict[str, Any], **kwargs: Any) -> dict[str, Any]
```

**Explanation (Inherited from `semantic_digital_twin.adapters.multi_sim.EntityConverter._post_convert`):** Post-processes the converted entity properties. This method can be overridden by subclasses to update the properties after conversion.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `entity`: `Body` — The object that was converted.
- `entity_props`: `dict[str, Any]` — The dictionary of properties that was converted.
- `**kwargs`: `Any`

**Returns:** `dict[str, Any]` — The updated dictionary of properties.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.adapters.multi_sim.EntityConverter._post_convert`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:408 (EntityConverter.convert)`

### Class `MujocoRegionConverter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L1581-L1589`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L1581-L1589) | **Bases:** `MujocoKinematicStructureEntityConverter`, `RegionConverter` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 0 test

Converts a region to the properties of a MuJoCo body.

#### `MujocoRegionConverter._post_convert`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L1586-L1589`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L1586-L1589) (4 LOC)

```python
def _post_convert(self, *, entity: Region, entity_props: dict[str, Any], **kwargs: Any) -> dict[str, Any]
```

**Explanation (Inherited from `semantic_digital_twin.adapters.multi_sim.EntityConverter._post_convert`):** Post-processes the converted entity properties. This method can be overridden by subclasses to update the properties after conversion.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `entity`: `Region` — The object that was converted.
- `entity_props`: `dict[str, Any]` — The dictionary of properties that was converted.
- `**kwargs`: `Any`

**Returns:** `dict[str, Any]` — The updated dictionary of properties.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.adapters.multi_sim.EntityConverter._post_convert`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:408 (EntityConverter.convert)`

### Class `MujocoGeomConverter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L1593-L1624`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L1593-L1624) | **Bases:** `MujocoConverter`, `ShapeConverter`, `ABC` | **Decorators:** `@dataclass` | **Class references:** 10 prod, 0 test

Converts a shape to the properties of a MuJoCo geom, visible and collidable
as the conversion asks.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `pos_str` | `str` | `'pos'` |  |
| `quat_str` | `str` | `'quat'` |  |
| `rgba_str` | `str` | `'rgba'` |  |
| `type` | `mujoco.mjtGeom` | `mujoco.mjtGeom.mjGEOM_SPHERE` |  |

#### `MujocoGeomConverter._post_convert`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L1604-L1624`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L1604-L1624) (21 LOC)

```python
def _post_convert(self, *, entity: Shape, entity_props: dict[str, Any], **kwargs: Any) -> dict[str, Any]
```

**Explanation (Inherited from `semantic_digital_twin.adapters.multi_sim.EntityConverter._post_convert`):** Post-processes the converted entity properties. This method can be overridden by subclasses to update the properties after conversion.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `entity`: `Shape` — The object that was converted.
- `entity_props`: `dict[str, Any]` — The dictionary of properties that was converted.
- `**kwargs`: `Any`

**Returns:** `dict[str, Any]` — The updated dictionary of properties.

**Implementation Details:**
- Key calls: `kwargs.get`, `entity_props.update`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.adapters.multi_sim.EntityConverter._post_convert`
- Overridden by: `semantic_digital_twin.adapters.multi_sim.MujocoBoxConverter._post_convert`, `semantic_digital_twin.adapters.multi_sim.MujocoSphereConverter._post_convert`, `semantic_digital_twin.adapters.multi_sim.MujocoCylinderConverter._post_convert`, `semantic_digital_twin.adapters.multi_sim.MujocoMeshConverter._post_convert`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:1642 (MujocoBoxConverter._post_convert)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:1667 (MujocoSphereConverter._post_convert)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:1691 (MujocoCylinderConverter._post_convert)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:1716 (MujocoMeshConverter._post_convert)`

### Class `MujocoBoxConverter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L1628-L1649`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L1628-L1649) | **Bases:** `MujocoGeomConverter`, `BoxConverter` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 0 test

Converts a box to the properties of a MuJoCo box geom.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `type` | `mujoco.mjtGeom` | `mujoco.mjtGeom.mjGEOM_BOX` |  |

#### `MujocoBoxConverter._post_convert`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L1635-L1649`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L1635-L1649) (15 LOC)

```python
def _post_convert(self, *, entity: Box, entity_props: dict[str, Any], **kwargs: Any) -> dict[str, Any]
```

**Explanation (Inherited from `semantic_digital_twin.adapters.multi_sim.EntityConverter._post_convert`):** Post-processes the converted entity properties. This method can be overridden by subclasses to update the properties after conversion.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `entity`: `Box` — The object that was converted.
- `entity_props`: `dict[str, Any]` — The dictionary of properties that was converted.
- `**kwargs`: `Any`

**Returns:** `dict[str, Any]` — The geom's properties, with the half extents of the box as its size.

**Implementation Details:**
- Key calls: `entity_props.update`, `MujocoGeomConverter._post_convert`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.adapters.multi_sim.MujocoGeomConverter._post_convert`, `semantic_digital_twin.adapters.multi_sim.EntityConverter._post_convert`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:408 (EntityConverter.convert)`

### Class `MujocoSphereConverter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L1653-L1672`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L1653-L1672) | **Bases:** `MujocoGeomConverter`, `SphereConverter` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 0 test

Converts a sphere to the properties of a MuJoCo sphere geom.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `type` | `mujoco.mjtGeom` | `mujoco.mjtGeom.mjGEOM_SPHERE` |  |

#### `MujocoSphereConverter._post_convert`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L1660-L1672`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L1660-L1672) (13 LOC)

```python
def _post_convert(self, *, entity: Sphere, entity_props: dict[str, Any], **kwargs: Any) -> dict[str, Any]
```

**Explanation (Inherited from `semantic_digital_twin.adapters.multi_sim.EntityConverter._post_convert`):** Post-processes the converted entity properties. This method can be overridden by subclasses to update the properties after conversion.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `entity`: `Sphere` — The object that was converted.
- `entity_props`: `dict[str, Any]` — The dictionary of properties that was converted.
- `**kwargs`: `Any`

**Returns:** `dict[str, Any]` — The geom's properties, with the radius of the sphere as its size.

**Implementation Details:**
- Key calls: `entity_props.update`, `MujocoGeomConverter._post_convert`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.adapters.multi_sim.MujocoGeomConverter._post_convert`, `semantic_digital_twin.adapters.multi_sim.EntityConverter._post_convert`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:408 (EntityConverter.convert)`

### Class `MujocoCylinderConverter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L1676-L1696`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L1676-L1696) | **Bases:** `MujocoGeomConverter`, `CylinderConverter` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 0 test

Converts a cylinder to the properties of a MuJoCo cylinder geom.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `type` | `mujoco.mjtGeom` | `mujoco.mjtGeom.mjGEOM_CYLINDER` |  |

#### `MujocoCylinderConverter._post_convert`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L1683-L1696`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L1683-L1696) (14 LOC)

```python
def _post_convert(self, *, entity: Cylinder, entity_props: dict[str, Any], **kwargs: Any) -> dict[str, Any]
```

**Explanation (Inherited from `semantic_digital_twin.adapters.multi_sim.EntityConverter._post_convert`):** Post-processes the converted entity properties. This method can be overridden by subclasses to update the properties after conversion.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `entity`: `Cylinder` — The object that was converted.
- `entity_props`: `dict[str, Any]` — The dictionary of properties that was converted.
- `**kwargs`: `Any`

**Returns:** `dict[str, Any]` — The geom's properties, with the radius and half the height of the cylinder as its size.

**Implementation Details:**
- Key calls: `entity_props.update`, `MujocoGeomConverter._post_convert`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.adapters.multi_sim.MujocoGeomConverter._post_convert`, `semantic_digital_twin.adapters.multi_sim.EntityConverter._post_convert`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:408 (EntityConverter.convert)`

### Class `MujocoMeshConverter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L1700-L1758`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L1700-L1758) | **Bases:** `MujocoGeomConverter`, `MeshConverter` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 6 test

Converts a mesh to the properties of a MuJoCo mesh geom, with its texture file
if it has one.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `type` | `mujoco.mjtGeom` | `mujoco.mjtGeom.mjGEOM_MESH` |  |

#### `MujocoMeshConverter._post_convert`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L1708-L1729`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L1708-L1729) (22 LOC)

```python
def _post_convert(self, *, entity: Mesh, entity_props: dict[str, Any], **kwargs: Any) -> dict[str, Any]
```

**Explanation (Inherited from `semantic_digital_twin.adapters.multi_sim.EntityConverter._post_convert`):** Post-processes the converted entity properties. This method can be overridden by subclasses to update the properties after conversion.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `entity`: `Mesh` — The object that was converted.
- `entity_props`: `dict[str, Any]` — The dictionary of properties that was converted.
- `**kwargs`: `Any`

**Returns:** `dict[str, Any]` — The geom's properties, with the mesh and the file of its texture, if it has one.

**Implementation Details:**
- Key calls: `isinstance`, `self._resolve_texture_file_path`, `str`, `entity_props.update`, `MujocoGeomConverter._post_convert`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.adapters.multi_sim.MujocoGeomConverter._post_convert`, `semantic_digital_twin.adapters.multi_sim.EntityConverter._post_convert`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:408 (EntityConverter.convert)`

#### `MujocoMeshConverter._resolve_texture_file_path`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L1732-L1758`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L1732-L1758) (27 LOC)

```python
@staticmethod
def _resolve_texture_file_path(material: Any, mesh_directory: str) -> str | None
```

**Explanation:** Resolves the on-disk texture image path for a `trimesh` `TextureVisuals.material` relative to `mesh_directory`. It checks `material.name`, `image.info.get('file_path')`, and `image.filename` (for `PIL.ImageFile.ImageFile`), returning the first existing file path or `None` for untextured/in-memory materials.

**Contract (Docstring):** Resolves the on-disk file backing a mesh's texture.

trimesh reports a texture path relative to the mesh file that references it, so
every candidate is resolved against that mesh's directory rather than the process
working directory. An already absolute candidate passes through unchanged.

**Parameters:**
- `material`: `Any` — The trimesh material (`TextureVisuals.material`) to resolve.
- `mesh_directory`: `str` — Directory of the mesh file the material came from.

**Returns:** `str | None` — The texture's file path, or `None` if the material has no image at all (a flat colour with no texture) or a programmatically generated image with no backing file.

**Implementation Details:**
- Key calls: `isinstance`, `os.path.join`, `os.path.isfile`, `candidates.append`, `image.info.get`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 5)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:1724 (MujocoMeshConverter._post_convert)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_mujoco_mesh_texture_resolution.py:38 (test_resolves_texture_from_material_name_when_it_is_a_real_file)`, `test/semantic_digital_twin_test/test_adapters/test_mujoco_mesh_texture_resolution.py:50 (test_resolves_texture_from_image_filename_when_material_name_is_not_a_file)`, `test/semantic_digital_twin_test/test_adapters/test_mujoco_mesh_texture_resolution.py:62 (test_resolves_texture_from_image_info_file_path)`, `test/semantic_digital_twin_test/test_adapters/test_mujoco_mesh_texture_resolution.py:73 (test_returns_none_for_a_programmatically_generated_texture_with_no_backing_file)`, `test/semantic_digital_twin_test/test_adapters/test_mujoco_mesh_texture_resolution.py:92 (test_resolves_texture_named_relative_to_its_mesh)`

### Class `MujocoJointConverter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L1762-L1778`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L1762-L1778) | **Bases:** `ConnectionConverter`, `ABC` | **Decorators:** `@dataclass` | **Class references:** 6 prod, 0 test

Converts a connection to the properties of a MuJoCo joint of `type`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `pos_str` | `str` | `'pos'` |  |
| `quat_str` | `str` | `'quat'` |  |
| `type` | `mujoco.mjtJoint` | `mujoco.mjtJoint.mjJNT_HINGE` |  |
| `armature_str` | `str` | `'armature'` |  |
| `dry_friction_str` | `str` | `'frictionloss'` |  |
| `damping_str` | `str` | `'damping'` |  |

#### `MujocoJointConverter._post_convert`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L1774-L1778`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L1774-L1778) (5 LOC)

```python
def _post_convert(self, *, entity: Connection, entity_props: dict[str, Any], **kwargs: Any) -> dict[str, Any]
```

**Explanation (Inherited from `semantic_digital_twin.adapters.multi_sim.EntityConverter._post_convert`):** Post-processes the converted entity properties. This method can be overridden by subclasses to update the properties after conversion.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `entity`: `Connection` — The object that was converted.
- `entity_props`: `dict[str, Any]` — The dictionary of properties that was converted.
- `**kwargs`: `Any`

**Returns:** `dict[str, Any]` — The updated dictionary of properties.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.adapters.multi_sim.EntityConverter._post_convert`
- Overridden by: `semantic_digital_twin.adapters.multi_sim.MujocoScrewAxisJointConverter._post_convert`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:1809 (MujocoScrewAxisJointConverter._post_convert)`

### Class `Mujoco1DOFJointConverter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L1782-L1784`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L1782-L1784) | **Bases:** `MujocoJointConverter`, `Connection1DOFConverter` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `axis_str` | `str` | `'axis'` |  |
| `range_str` | `str` | `'range'` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MujocoScrewAxisJointConverter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L1788-L1824`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L1788-L1824) | **Bases:** `Mujoco1DOFJointConverter`, `ConnectionScrewAxisConverter` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

Converts a screw axis connection to a MuJoCo hinge or slide joint, after how its
screw axis behaves.

#### `MujocoScrewAxisJointConverter._post_convert`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L1796-L1824`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L1796-L1824) (29 LOC)

```python
def _post_convert(self, *, entity: ScrewAxisConnection, entity_props: dict[str, Any], **kwargs: Any) -> dict[str, Any]
```

**Explanation:** Finalizes a `ScrewAxisConnection`'s MuJoCo joint properties, raising `ScrewJointUnsupportedByMujocoError` if the joint is helical (both rotating and translating). Because MuJoCo joints have no orientation attribute, it rotates the joint `axis` by `quat` into the child frame, deletes `quat`, sets `mjJNT_SLIDE` for prismatic connections, and strips incomplete ranges containing `None`.

**Inherited Contract (`semantic_digital_twin.adapters.multi_sim.EntityConverter._post_convert`):** Post-processes the converted entity properties. This method can be overridden by subclasses to update the properties after conversion.

**Parameters:**
- `entity`: `ScrewAxisConnection` — The object that was converted.
- `entity_props`: `dict[str, Any]` — The dictionary of properties that was converted.
- `**kwargs`: `Any`

**Returns:** `dict[str, Any]` — The updated dictionary of properties.

**Implementation Details:**
- Key calls: `any`, `entity_props.pop`, `numpy.allclose`, `numpy.array`, `Rotation.from_quat`, `R_joint.apply(joint_axis).tolist`, `R_joint.apply`, `MujocoJointConverter._post_convert`, `ScrewJointUnsupportedByMujocoError`
- Raises: `ScrewJointUnsupportedByMujocoError` (if the connection rotates and translates at once.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.adapters.multi_sim.MujocoJointConverter._post_convert`, `semantic_digital_twin.adapters.multi_sim.EntityConverter._post_convert`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:408 (EntityConverter.convert)`

### Class `Mujoco6DOFJointConverter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L1828-L1829`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L1828-L1829) | **Bases:** `MujocoJointConverter`, `Connection6DOFConverter` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `type` | `mujoco.mjtJoint` | `mujoco.mjtJoint.mjJNT_FREE` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SimulatorElementNames`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L1833-L1839`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L1833-L1839) | **Bases:** `UniqueEntityNames` | **Decorators:** `@dataclass` | **Class references:** 6 prod, 3 test

Names one kind of simulator element, such as every body, unique among that kind.

#### `SimulatorElementNames.preferred_name`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L1838-L1839`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L1838-L1839) (2 LOC)

```python
def preferred_name(self, entity: WorldEntityWithID) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `entity`: `WorldEntityWithID` — The entity to name.

**Returns:** `str` — the name the entity gets unless another entity already has it.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.datastructures.unique_entity_names.UniqueEntityNames.preferred_name) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.datastructures.unique_entity_names.UniqueEntityNames.preferred_name`

### Class `SimulatorModelNames`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L1843-L1882`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L1843-L1882) | **Decorators:** `@dataclass` | **Class references:** 8 prod, 4 test

The name every entity of a world is built into a simulator model under.

Each kind of element has its own names, as the simulator only requires names to be
unique among one kind.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_bodies` | `SimulatorElementNames` | `field(init=False, default_factory=SimulatorElementNames)` | The names of the bodies, which bodies and regions both become. |
| `_joints` | `SimulatorElementNames` | `field(init=False, default_factory=SimulatorElementNames)` | The names of the joints, which connections become. |
| `_actuators` | `SimulatorElementNames` | `field(init=False, default_factory=SimulatorElementNames)` | The names of the actuators. |

#### `SimulatorModelNames.of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L1872-L1882`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L1872-L1882) (11 LOC)

```python
def of(self, entity: KinematicStructureEntity | Connection | Actuator) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `entity`: `KinematicStructureEntity | Connection | Actuator` — An entity built into the model.

**Returns:** `str` — The name the entity is built into the model under, giving it one if it has none yet.

**Implementation Details:**
- Key calls: `self._bodies.assign`, `isinstance`, `self._actuators.assign`, `self._joints.assign`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (13 sites) (cross-pkg: 0, intra-pkg: 13, dynamic: 0, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2022 (MujocoSingleJoint.build)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2072 (MujocoSingleJoint._mimicked_joint_name)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2082 (MujocoSingleJoint.joint_name_of)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:3293 (MujocoBuilder._build_actuator)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:3418 (MujocoBuilder._build_mujoco_body)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:3557 (MujocoBuilder.body_spec_of)` (+7 more)
- Test references: `test/semantic_digital_twin_test/test_adapters/test_mujoco_entity_names.py:314 (test_a_camera_is_built_into_the_body_it_is_attached_to)`, `test/semantic_digital_twin_test/test_adapters/test_mujoco_entity_names.py:423 (test_each_equally_named_servo_is_commanded_with_its_own_set_point)`

### Class `MujocoConnectionJoints`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L1892-L2010`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L1892-L2010) | **Bases:** `Generic[ConnectionType]`, `SubClassSafeGeneric`, `ABC` | **Decorators:** `@dataclass` | **Class references:** 10 prod, 6 test

How a connection is realised by the joints of a MuJoCo model: which joints it is
built as, which values they start at, and which of them moves each of its degrees of
freedom.

A realisation binds the type of connection it realises; a subclass of that type is
realised the same way unless a realisation for a more specific type exists. The
builder looks up the realisation of a connection by the connection's type, so a new
kind of connection is simulated by adding a subclass for it instead of changing the
builder.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `connection` | `ConnectionType` | *(required)* | The connection realised. |
| `world` | `World` | *(required)* | The world the connection belongs to. |
| `element_names` | `SimulatorModelNames` | *(required)* | The name every entity of the world is built into the model under. |

#### `MujocoConnectionJoints.of`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L1921-L1936`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L1921-L1936) (16 LOC)

```python
@classmethod
def of(cls, connection: Connection, world: World, element_names: SimulatorModelNames) -> MujocoConnectionJoints
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `connection`: `Connection` — A connection in the world.
- `world`: `World` — The world the connection belongs to.
- `element_names`: `SimulatorModelNames` — The name every entity of the world is built into the model under.

**Returns:** `MujocoConnectionJoints` — The realisation for the most specific type the connection is of.

**Implementation Details:**
- Key calls: `cls._realisation_for_type(type(connection))`, `cls._realisation_for_type`, `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (7 sites) (cross-pkg: 0, intra-pkg: 7, dynamic: 0, tests: 4)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2933 (MujocoBuilder._end_build)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:3285 (MujocoBuilder._build_connection)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:3359 (MujocoBuilder._transmission_for_degree_of_freedom)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4079 (MujocoActuatorSpawner._spawn_actuator)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4436 (MujocoSynchronizer._read_measured_positions)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4557 (MujocoSynchronizer._actuator_controls)` (+1 more)
- Test references: `test/semantic_digital_twin_test/test_adapters/test_mujoco_differential_drive.py:130 (test_a_differential_drive_is_built_by_its_own_realisation)`, `test/semantic_digital_twin_test/test_robots/test_pr2_mujoco.py:223 (test_each_connection_is_built_by_the_realisation_for_its_type)`, `test/semantic_digital_twin_test/test_robots/test_pr2_mujoco.py:227 (test_each_connection_is_built_by_the_realisation_for_its_type)`, `test/semantic_digital_twin_test/test_robots/test_pr2_mujoco.py:231 (test_each_connection_is_built_by_the_realisation_for_its_type)`

#### `MujocoConnectionJoints._realisation_for_type`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L1940-L1962`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L1940-L1962) (23 LOC)

```python
@classmethod
@lru_cache(maxsize=None)
def _realisation_for_type(cls, connection_type: type[Connection]) -> type[MujocoConnectionJoints]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `connection_type`: `type[Connection]` — The type of a connection.

**Returns:** `type[MujocoConnectionJoints]` — The realisation for the most specific type a connection of that type is of.

**Implementation Details:**
- Key calls: `NotImplementedError`, `recursive_subclasses`, `realisation.get_type_of_generic_parameter`
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:1934 (MujocoConnectionJoints.of)`

#### `MujocoConnectionJoints.build`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L1965-L1970`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L1965-L1970) (6 LOC)

```python
@abstractmethod
def build(self, builder: MujocoBuilder) -> None
```

**Explanation:** Add the joints realising the connection to the model being built.

**Parameters:**
- `builder`: `MujocoBuilder` — The builder whose model they are added to.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.adapters.multi_sim.MujocoSingleJoint.build`, `semantic_digital_twin.adapters.multi_sim.MujocoNoJoint.build`, `semantic_digital_twin.adapters.multi_sim.MujocoWheeledDriveJoints.build`, `semantic_digital_twin.adapters.multi_sim.MujocoDifferentialDriveJoints.build`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:3285 (MujocoBuilder._build_connection)`

#### `MujocoConnectionJoints.home_joint_positions`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L1973-L1976`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L1973-L1976) (4 LOC)

```python
@abstractmethod
def home_joint_positions(self) -> list[float]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `list[float]` — The values the joints start at, in the order they are built in.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.adapters.multi_sim.MujocoSingleJoint.home_joint_positions`, `semantic_digital_twin.adapters.multi_sim.MujocoFreeJoint.home_joint_positions`, `semantic_digital_twin.adapters.multi_sim.MujocoNoJoint.home_joint_positions`, `semantic_digital_twin.adapters.multi_sim.MujocoWheeledDriveJoints.home_joint_positions`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2933 (MujocoBuilder._end_build)`

#### `MujocoConnectionJoints.joint_name_of`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L1979-L1983`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L1979-L1983) (5 LOC)

```python
@abstractmethod
def joint_name_of(self, degree_of_freedom: DegreeOfFreedom) -> str
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `degree_of_freedom`: `DegreeOfFreedom` — One of the connection's degrees of freedom.

**Returns:** `str` — The name of the joint moving it.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.adapters.multi_sim.MujocoSingleJoint.joint_name_of`, `semantic_digital_twin.adapters.multi_sim.MujocoNoJoint.joint_name_of`, `semantic_digital_twin.adapters.multi_sim.MujocoWheeledDriveJoints.joint_name_of`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:3359 (MujocoBuilder._transmission_for_degree_of_freedom)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4079 (MujocoActuatorSpawner._spawn_actuator)`

#### `MujocoConnectionJoints.control_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L1985-L1991`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L1985-L1991) (7 LOC)

```python
def control_of(self, actuator: Actuator) -> float
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `actuator`: `Actuator` — An actuator driving one of the connection's degrees of freedom.

**Returns:** `float` — The control input of the MuJoCo actuator realising it: by default the actuator's set point.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.adapters.multi_sim.MujocoOmniDriveJoints.control_of`, `semantic_digital_twin.adapters.multi_sim.MujocoDifferentialDriveJoints.control_of`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2379 (MujocoOmniDriveJoints.control_of)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2472 (MujocoDifferentialDriveJoints.control_of)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4557 (MujocoSynchronizer._actuator_controls)`

#### `MujocoConnectionJoints.own_actuator_controls`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L1993-L1999`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L1993-L1999) (7 LOC)

```python
def own_actuator_controls(self) -> dict[str, float]
```

**Explanation:** Implementation defined in source.

**Returns:** `dict[str, float]` — The control input of every MuJoCo actuator the realisation builds itself, beyond those realising the world's actuators, by its name; none by default.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.adapters.multi_sim.MujocoDifferentialDriveJoints.own_actuator_controls`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4563 (MujocoSynchronizer._actuator_controls)`

#### `MujocoConnectionJoints.measured_positions`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2001-L2010`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2001-L2010) (10 LOC)

```python
def measured_positions(self, simulator: MujocoSimulator) -> dict[DegreeOfFreedom, float]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `simulator`: `MujocoSimulator` — The simulator running the model.

**Returns:** `dict[DegreeOfFreedom, float]` — The position of each degree of freedom of the connection that the simulation measures beyond its joints' own, such as a drive's odometry; none by default.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.adapters.multi_sim.MujocoWheeledDriveJoints.measured_positions`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4436 (MujocoSynchronizer._read_measured_positions)`

### Class `MujocoSingleJoint`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2014-L2082`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2014-L2082) | **Bases:** `MujocoConnectionJoints[ConnectionType]` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

A connection built as the one joint `MujocoJointConverter` converts it to,
named after the connection.

#### `MujocoSingleJoint.build`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2020-L2052`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2020-L2052) (33 LOC)

```python
def build(self, builder: MujocoBuilder) -> None
```

**Explanation:** Adds a single MuJoCo joint to the child body in `builder.spec` from `MujocoJointConverter.convert(self.connection)`. If `equality_joint` is present it registers a `mjEQ_JOINT` equality constraint with polynomial coefficients against `_mimicked_joint_name()`; it also applies optional `MujocoJoint` stiffness (handling MuJoCo `< 3.7`) and `actfrcrange`, raising `MujocoEntityNotFoundError` if `add_joint` fails.

**Inherited Contract (`semantic_digital_twin.adapters.multi_sim.MujocoConnectionJoints.build`):** Add the joints realising the connection to the model being built.

**Parameters:**
- `builder`: `MujocoBuilder` — The builder whose model they are added to.

**Returns:** `None`

**Implementation Details:**
- Key calls: `MujocoEntityNotFoundError`, `builder.body_spec_of(self.connection.child).add_joint`, `builder.body_spec_of`, `mujoco.mj_version`, `self.connection.get_simulator_property_of_type`, `joint_props.pop`, `builder.spec.add_equality`, `self._mimicked_joint_name`, `numpy.array`, `len` (+2 more)
- Raises: `MujocoEntityNotFoundError`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.multi_sim.MujocoConnectionJoints.build) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.multi_sim.MujocoConnectionJoints.build`

#### `MujocoSingleJoint._mimicked_joint_name`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2054-L2072`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2054-L2072) (19 LOC)

```python
def _mimicked_joint_name(self) -> str
```

**Explanation:** Implementation defined in source.

**Returns:** `str` — The name of the joint of the connection that the degree of freedom this connection mimics is named after, or the name of the degree of freedom if no connection is.

**Implementation Details:**
- Key calls: `self.element_names.of`, `next`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2030 (MujocoSingleJoint.build)`

#### `MujocoSingleJoint.home_joint_positions`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2074-L2079`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2074-L2079) (6 LOC)

```python
def home_joint_positions(self) -> list[float]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[float]` — The values the joints start at, in the order they are built in.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.multi_sim.MujocoConnectionJoints.home_joint_positions) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.multi_sim.MujocoConnectionJoints.home_joint_positions`
- Overridden by: `semantic_digital_twin.adapters.multi_sim.MujocoFreeJoint.home_joint_positions`

#### `MujocoSingleJoint.joint_name_of`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2081-L2082`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2081-L2082) (2 LOC)

```python
def joint_name_of(self, degree_of_freedom: DegreeOfFreedom) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `degree_of_freedom`: `DegreeOfFreedom` — One of the connection's degrees of freedom.

**Returns:** `str` — The name of the joint moving it.

**Implementation Details:**
- Key calls: `self.element_names.of`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.multi_sim.MujocoConnectionJoints.joint_name_of) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.multi_sim.MujocoConnectionJoints.joint_name_of`

### Class `MujocoConnectionJoint`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2086-L2089`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2086-L2089) | **Bases:** `MujocoSingleJoint[Connection]` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 2 test

A connection no more specific realisation exists for, built as a single joint.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MujocoFreeJoint`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2093-L2113`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2093-L2113) | **Bases:** `MujocoSingleJoint[Connection6DoF]` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 0 test

A 6DoF connection, built as a free joint.

#### `MujocoFreeJoint.home_joint_positions`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2098-L2113`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2098-L2113) (16 LOC)

```python
def home_joint_positions(self) -> list[float]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[float]` — The values the joints start at, in the order they are built in.

**Implementation Details:**
- Key calls: `self.connection.origin_as_position_quaternion().evaluate`, `self.connection.origin_as_position_quaternion`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.multi_sim.MujocoConnectionJoints.home_joint_positions) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.multi_sim.MujocoSingleJoint.home_joint_positions`, `semantic_digital_twin.adapters.multi_sim.MujocoConnectionJoints.home_joint_positions`

### Class `MujocoNoJoint`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2117-L2133`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2117-L2133) | **Bases:** `MujocoConnectionJoints[ConnectionType]` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

A connection built as no joint at all: in MuJoCo, every body not connected to its
parent by a joint is fixed to it.

#### `MujocoNoJoint.build`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2123-L2124`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2123-L2124) (2 LOC)

```python
def build(self, builder: MujocoBuilder) -> None
```

**Explanation (Inherited from `semantic_digital_twin.adapters.multi_sim.MujocoConnectionJoints.build`):** Add the joints realising the connection to the model being built.

No-op / placeholder implementation (`pass`, `...`, or `NotImplementedError`).

**Parameters:**
- `builder`: `MujocoBuilder` — The builder whose model they are added to.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.multi_sim.MujocoConnectionJoints.build) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.multi_sim.MujocoConnectionJoints.build`

#### `MujocoNoJoint.home_joint_positions`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2126-L2127`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2126-L2127) (2 LOC)

```python
def home_joint_positions(self) -> list[float]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[float]` — The values the joints start at, in the order they are built in.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.multi_sim.MujocoConnectionJoints.home_joint_positions) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.multi_sim.MujocoConnectionJoints.home_joint_positions`

#### `MujocoNoJoint.joint_name_of`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2129-L2133`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2129-L2133) (5 LOC)

```python
def joint_name_of(self, degree_of_freedom: DegreeOfFreedom) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `degree_of_freedom`: `DegreeOfFreedom` — One of the connection's degrees of freedom.

**Returns:** `str` — The name of the joint moving it.

**Implementation Details:**
- Key calls: `MujocoEntityNotFoundError`
- Raises: `MujocoEntityNotFoundError`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.multi_sim.MujocoConnectionJoints.joint_name_of) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.multi_sim.MujocoConnectionJoints.joint_name_of`

### Class `MujocoFixedConnectionJoints`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2137-L2140`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2137-L2140) | **Bases:** `MujocoNoJoint[FixedConnection]` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 2 test

A fixed connection, built as no joint at all.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `DriveAxis`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2144-L2168`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2144-L2168) | **Decorators:** `@dataclass` | **Class references:** 10 prod, 0 test

One of the joints a wheeled drive's base moves across the floor with.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `measured` | `DegreeOfFreedom` | *(required)* | The degree of freedom the joint's position is measured as. |
| `joint_type` | `mujoco.mjtJoint` | *(required)* | The kind of joint. |
| `direction` | `NDArray[numpy.float64]` | *(required)* | The joint's axis in the drive's `odom` frame. |
| `commanded` | `DegreeOfFreedom \| None` | `None` | The degree of freedom whose servo drives the joint; `None` where no servo of the world drives it. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MujocoWheeledDriveJoints`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2178-L2329`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2178-L2329) | **Bases:** `MujocoConnectionJoints[DriveType]`, `ABC` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

A wheeled drive. If servos drive the degrees of freedom it is commanded with, it is
built as a slide along x, a slide along y and a hinge about z, all in the drive's
`odom` frame: the servos push its base across the floor at the commanded
velocity, and the positions the joints reach are the drive's odometry. Otherwise it
is built as no joint at all and its base stays where it is built.

The joints hold the base at its height, so no floor can carry it; the bodies the
drive carries do not collide with any `Floor`, which would only drag them.

#### `MujocoWheeledDriveJoints.kind`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2192-L2196`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2192-L2196) (5 LOC)

```python
@classproperty
@abstractmethod
def kind(cls) -> str
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `str` — What the drive's joints are named as, after the robot the drive moves and before the axis each joint moves along.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.adapters.multi_sim.MujocoOmniDriveJoints.kind`, `semantic_digital_twin.adapters.multi_sim.MujocoDifferentialDriveJoints.kind`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2293 (MujocoWheeledDriveJoints.joint_name_of)`

#### `MujocoWheeledDriveJoints.axes_when_servoed`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2200-L2204`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2200-L2204) (5 LOC)

```python
@property
@abstractmethod
def axes_when_servoed(self) -> list[DriveAxis]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `list[DriveAxis]` — The joints the base moves with, in the order they are built in, once servos drive it.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.adapters.multi_sim.MujocoOmniDriveJoints.axes_when_servoed`, `semantic_digital_twin.adapters.multi_sim.MujocoDifferentialDriveJoints.axes_when_servoed`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2258 (MujocoWheeledDriveJoints.axes)`

#### `MujocoWheeledDriveJoints.servoed`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2207-L2214`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2207-L2214) (8 LOC)

```python
@property
def servoed(self) -> bool
```

**Explanation:** Read-only property returning `{degree_of_freedom.id for degree_of_freedom in self.connection.active_dofs} <= self._actuated_degree_of_freedom_ids`.

**Returns:** `bool` — Whether servos drive every degree of freedom the drive is commanded with.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2258 (MujocoWheeledDriveJoints.axes)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2448 (MujocoDifferentialDriveJoints.build)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2480 (MujocoDifferentialDriveJoints.own_actuator_controls)`

#### `MujocoWheeledDriveJoints._actuated_degree_of_freedom_ids`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2217-L2225`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2217-L2225) (9 LOC)

```python
@property
def _actuated_degree_of_freedom_ids(self) -> set[UUID]
```

**Explanation:** Read-only property returning `{degree_of_freedom.id for actuator in self.world.actuators for degree_of_freedom in actuator.dofs}`.

**Returns:** `set[UUID]` — The id of every degree of freedom of the world a servo drives.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2214 (MujocoWheeledDriveJoints.servoed)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2234 (MujocoWheeledDriveJoints.carried_bodies)`

#### `MujocoWheeledDriveJoints.carried_bodies`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2228-L2250`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2228-L2250) (23 LOC)

```python
@property
def carried_bodies(self) -> list[Body]
```

**Explanation:** Read-only property returning `carried`.

**Returns:** `list[Body]` — The colliding bodies the drive holds at its base's height: the base and every body hanging from it through joints no servo drives, such as its wheels and casters.

**Implementation Details:**
- Key calls: `unvisited.pop`, `isinstance`, `carried.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2275 (MujocoWheeledDriveJoints.build)`

#### `MujocoWheeledDriveJoints.axes`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2253-L2258`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2253-L2258) (6 LOC)

```python
@property
def axes(self) -> list[DriveAxis]
```

**Explanation:** Read-only property returning `self.axes_when_servoed if self.servoed else []`.

**Returns:** `list[DriveAxis]` — The joints the base moves with, in the order they are built in; none if the drive is not servoed.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 7)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2261 (MujocoWheeledDriveJoints.build)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2281 (MujocoWheeledDriveJoints.home_joint_positions)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2290 (MujocoWheeledDriveJoints.joint_name_of)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2308 (MujocoWheeledDriveJoints.measured_positions)`
- Test references: `test/semantic_digital_twin_test/test_plotters/test_world_state_trajectory_plotter.py:178 (test_physical_width_and_time_normalization)`, `test/semantic_digital_twin_test/test_plotters/test_world_state_trajectory_plotter.py:209 (test_subplot_titles_labels_and_shared_xlabel)`, `test/semantic_digital_twin_test/test_plotters/test_world_state_trajectory_plotter.py:244 (test_a_short_trajectory_is_widened_to_the_minimum_plot_width)`, `test/semantic_digital_twin_test/test_plotters/test_world_state_trajectory_plotter.py:275 (test_the_time_axis_numbers_ticks_at_least_the_minimum_distance_apart)`, `test/semantic_digital_twin_test/test_plotters/test_world_state_trajectory_plotter.py:313 (test_center_positions_and_suppression_rules)` (+2 more)

#### `MujocoWheeledDriveJoints.build`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2260-L2278`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2260-L2278) (19 LOC)

```python
def build(self, builder: MujocoBuilder) -> None
```

**Explanation (Inherited from `semantic_digital_twin.adapters.multi_sim.MujocoConnectionJoints.build`):** Add the joints realising the connection to the model being built.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `builder`: `MujocoBuilder` — The builder whose model they are added to.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.world.get_semantic_annotations_by_type`, `builder.exclude_contact`, `child_body_spec.add_joint`, `self.joint_name_of`, `(child_T_connection[:3, :3] @ axis.direction).tolist`, `child_T_connection[:3, 3].tolist`, `HomogeneousTransformationMatrix.invert_numeric_matrix`, `self.connection.connection_T_child_expression.to_np`, `builder.body_spec_of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.multi_sim.MujocoConnectionJoints.build`
- Overridden by: `semantic_digital_twin.adapters.multi_sim.MujocoDifferentialDriveJoints.build`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2447 (MujocoDifferentialDriveJoints.build)`

#### `MujocoWheeledDriveJoints.home_joint_positions`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2280-L2281`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2280-L2281) (2 LOC)

```python
def home_joint_positions(self) -> list[float]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[float]` — The values the joints start at, in the order they are built in.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.multi_sim.MujocoConnectionJoints.home_joint_positions) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.multi_sim.MujocoConnectionJoints.home_joint_positions`

#### `MujocoWheeledDriveJoints.joint_name_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2283-L2297`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2283-L2297) (15 LOC)

```python
def joint_name_of(self, degree_of_freedom: DegreeOfFreedom) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `degree_of_freedom`: `DegreeOfFreedom` — A degree of freedom the drive is commanded with or measured as.

**Returns:** `str` — The name of the joint it belongs to, after the robot the drive moves and the axis the joint moves along.

**Implementation Details:**
- Key calls: `MujocoEntityNotFoundError`
- Raises: `MujocoEntityNotFoundError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.multi_sim.MujocoConnectionJoints.joint_name_of`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2270 (MujocoWheeledDriveJoints.build)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2310 (MujocoWheeledDriveJoints.measured_positions)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2435 (MujocoDifferentialDriveJoints.sideways_servo_name)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2458 (MujocoDifferentialDriveJoints.build)`

#### `MujocoWheeledDriveJoints.measured_positions`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2299-L2317`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2299-L2317) (19 LOC)

```python
def measured_positions(self, simulator: MujocoSimulator) -> dict[DegreeOfFreedom, float]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `simulator`: `MujocoSimulator` — The simulator running the model.

**Returns:** `dict[DegreeOfFreedom, float]` — The drive's odometry: the x, y and yaw its joints have reached.

**Implementation Details:**
- Key calls: `mujoco.mj_name2id`, `self.joint_name_of`, `float`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.multi_sim.MujocoConnectionJoints.measured_positions) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.multi_sim.MujocoConnectionJoints.measured_positions`

#### `MujocoWheeledDriveJoints._in_odom`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2319-L2329`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2319-L2329) (11 LOC)

```python
def _in_odom(self, base_velocity: NDArray[numpy.float64]) -> NDArray[numpy.float64]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `base_velocity`: `NDArray[numpy.float64]` — A velocity along the base's x and y.

**Returns:** `NDArray[numpy.float64]` — The same velocity along the x and the y of the drive's `odom`, turned by the drive's yaw, as the drive's `update_state` turns it.

**Implementation Details:**
- Key calls: `numpy.array`, `numpy.cos`, `numpy.sin`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2381 (MujocoOmniDriveJoints.control_of)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2444 (MujocoDifferentialDriveJoints._forward_velocity_in_odom)`

### Class `MujocoOmniDriveJoints`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2333-L2389`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2333-L2389) | **Bases:** `MujocoWheeledDriveJoints[OmniDrive]` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 2 test

An omnidirectional drive, whose servos drive its velocities along the base's x and
y and its yaw.

#### `MujocoOmniDriveJoints.kind`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2340-L2341`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2340-L2341) (2 LOC)

```python
@classproperty
def kind(cls) -> str
```

**Explanation:** Class-level property returning `'omni_drive'`.

**Returns:** `str` — What the drive's joints are named as, after the robot the drive moves and before the axis each joint moves along.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.multi_sim.MujocoWheeledDriveJoints.kind) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.multi_sim.MujocoWheeledDriveJoints.kind`

#### `MujocoOmniDriveJoints.axes_when_servoed`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2344-L2365`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2344-L2365) (22 LOC)

```python
@property
def axes_when_servoed(self) -> list[DriveAxis]
```

**Explanation:** Read-only property returning `[DriveAxis(measured=drive.x, joint_type=mujoco.mjtJoint.mjJNT_SLIDE, direction=numpy.array([1.0, 0.0, 0.0]), commanded=drive.x_velocity), DriveAxis(measured=drive.y, joint_type=muj`.

**Returns:** `list[DriveAxis]` — The joints the base moves with, in the order they are built in, once servos drive it.

**Implementation Details:**
- Key calls: `DriveAxis`, `numpy.array`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.multi_sim.MujocoWheeledDriveJoints.axes_when_servoed) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.multi_sim.MujocoWheeledDriveJoints.axes_when_servoed`

#### `MujocoOmniDriveJoints.control_of`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2367-L2389`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2367-L2389) (23 LOC)

```python
def control_of(self, actuator: Actuator) -> float
```

**Explanation:** The drive is commanded with velocities in the frame of its base, while the
slides move along the axes of its `odom`, so the commanded translational
velocity is turned by the drive's yaw.

**Parameters:**
- `actuator`: `Actuator` — An actuator driving one of the drive's degrees of freedom.

**Returns:** `float` — The velocity the joint it reaches is commanded to.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `float`, `self._in_odom`, `numpy.array`, `super().control_of`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.multi_sim.MujocoConnectionJoints.control_of) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.multi_sim.MujocoConnectionJoints.control_of`

### Class `MujocoDifferentialDriveJoints`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2393-L2482`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2393-L2482) | **Bases:** `MujocoWheeledDriveJoints[DifferentialDrive]` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 2 test

A differential drive, whose servos drive its velocity along the base's x and its
yaw.

The base only moves along its own x, which in `odom` takes both slides, so the
slide along y gets a velocity servo of its own, with the gains of the servo of the
forward velocity.

#### `MujocoDifferentialDriveJoints.kind`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2404-L2405`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2404-L2405) (2 LOC)

```python
@classproperty
def kind(cls) -> str
```

**Explanation:** Class-level property returning `'differential_drive'`.

**Returns:** `str` — What the drive's joints are named as, after the robot the drive moves and before the axis each joint moves along.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.multi_sim.MujocoWheeledDriveJoints.kind) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.multi_sim.MujocoWheeledDriveJoints.kind`

#### `MujocoDifferentialDriveJoints.axes_when_servoed`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2408-L2428`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2408-L2428) (21 LOC)

```python
@property
def axes_when_servoed(self) -> list[DriveAxis]
```

**Explanation:** Read-only property returning `[DriveAxis(measured=drive.x, joint_type=mujoco.mjtJoint.mjJNT_SLIDE, direction=numpy.array([1.0, 0.0, 0.0]), commanded=drive.x_velocity), DriveAxis(measured=drive.y, joint_type=muj`.

**Returns:** `list[DriveAxis]` — The joints the base moves with, in the order they are built in, once servos drive it.

**Implementation Details:**
- Key calls: `DriveAxis`, `numpy.array`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.multi_sim.MujocoWheeledDriveJoints.axes_when_servoed) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.multi_sim.MujocoWheeledDriveJoints.axes_when_servoed`

#### `MujocoDifferentialDriveJoints.sideways_servo_name`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2431-L2435`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2431-L2435) (5 LOC)

```python
@property
def sideways_servo_name(self) -> str
```

**Explanation:** Read-only property returning `f'{self.joint_name_of(self.connection.y)}_servo'`.

**Returns:** `str` — The name of the servo of the slide along y.

**Implementation Details:**
- Key calls: `self.joint_name_of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2457 (MujocoDifferentialDriveJoints.build)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2482 (MujocoDifferentialDriveJoints.own_actuator_controls)`

#### `MujocoDifferentialDriveJoints._forward_velocity_in_odom`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2438-L2444`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2438-L2444) (7 LOC)

```python
@property
def _forward_velocity_in_odom(self) -> NDArray[numpy.float64]
```

**Explanation:** Read-only property returning `self._in_odom(numpy.array([forward_velocity, 0.0]))`.

**Returns:** `NDArray[numpy.float64]` — The velocity the drive is commanded to along its base's x, along the x and the y of its `odom`.

**Implementation Details:**
- Key calls: `self._in_odom`, `numpy.array`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2473 (MujocoDifferentialDriveJoints.control_of)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2482 (MujocoDifferentialDriveJoints.own_actuator_controls)`

#### `MujocoDifferentialDriveJoints.build`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2446-L2459`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2446-L2459) (14 LOC)

```python
def build(self, builder: MujocoBuilder) -> None
```

**Explanation (Inherited from `semantic_digital_twin.adapters.multi_sim.MujocoConnectionJoints.build`):** Add the joints realising the connection to the model being built.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `builder`: `MujocoBuilder` — The builder whose model they are added to.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `builder.build_actuator_on_joint`, `self.joint_name_of`, `super().build`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.multi_sim.MujocoWheeledDriveJoints.build, semantic_digital_twin.adapters.multi_sim.MujocoConnectionJoints.build) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.multi_sim.MujocoWheeledDriveJoints.build`, `semantic_digital_twin.adapters.multi_sim.MujocoConnectionJoints.build`

#### `MujocoDifferentialDriveJoints.control_of`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2461-L2473`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2461-L2473) (13 LOC)

```python
def control_of(self, actuator: Actuator) -> float
```

**Explanation:** The forward velocity is commanded along the base's x, while the slide moves
along the x of its `odom`, so it is turned by the drive's yaw.

**Parameters:**
- `actuator`: `Actuator` — An actuator driving one of the drive's degrees of freedom.

**Returns:** `float` — The velocity the joint it reaches is commanded to.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `float`, `super().control_of`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.multi_sim.MujocoConnectionJoints.control_of) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.multi_sim.MujocoConnectionJoints.control_of`

#### `MujocoDifferentialDriveJoints.own_actuator_controls`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2475-L2482`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2475-L2482) (8 LOC)

```python
def own_actuator_controls(self) -> dict[str, float]
```

**Explanation:** Implementation defined in source.

**Returns:** `dict[str, float]` — The velocity the slide along y is commanded to: the forward velocity, turned by the drive's yaw.

**Implementation Details:**
- Key calls: `float`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.multi_sim.MujocoConnectionJoints.own_actuator_controls) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.multi_sim.MujocoConnectionJoints.own_actuator_controls`

### Class `MujocoActuatorConverter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2486-L2487`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2486-L2487) | **Bases:** `ActuatorConverter`, `ABC` | **Decorators:** `@dataclass` | **Class references:** 5 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `entity_type` | `ClassVar[type[Actuator]]` | `Actuator` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MujocoGeneralActuatorConverter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2491-L2503`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2491-L2503) | **Bases:** `MujocoActuatorConverter`, `ActuatorConverter` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 0 test

Converts an actuator to the properties of the MuJoCo actuator its
`MujocoActuator` simulator property describes.

#### `MujocoGeneralActuatorConverter._post_convert`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2497-L2503`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2497-L2503) (7 LOC)

```python
def _post_convert(self, *, entity: Actuator, entity_props: dict[str, Any], **kwargs: Any) -> dict[str, Any]
```

**Explanation (Inherited from `semantic_digital_twin.adapters.multi_sim.EntityConverter._post_convert`):** Post-processes the converted entity properties. This method can be overridden by subclasses to update the properties after conversion.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `entity`: `Actuator` — The object that was converted.
- `entity_props`: `dict[str, Any]` — The dictionary of properties that was converted.
- `**kwargs`: `Any`

**Returns:** `dict[str, Any]` — The updated dictionary of properties.

**Implementation Details:**
- Key calls: `entity_props.update`, `mujoco_actuator.to_dict`, `entity.get_simulator_property_of_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.adapters.multi_sim.EntityConverter._post_convert`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:408 (EntityConverter.convert)`

### Class `MujocoPositionServoConverter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2507-L2519`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2507-L2519) | **Bases:** `MujocoActuatorConverter` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 0 test

Converts a position servo to the properties of the MuJoCo actuator realising it
(see `MujocoActuator.create_servo`).

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `entity_type` | `ClassVar[type[PositionServo]]` | `PositionServo` |  |

#### `MujocoPositionServoConverter._post_convert`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2515-L2519`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2515-L2519) (5 LOC)

```python
def _post_convert(self, *, entity: PositionServo, entity_props: dict[str, Any], **kwargs: Any) -> dict[str, Any]
```

**Explanation (Inherited from `semantic_digital_twin.adapters.multi_sim.EntityConverter._post_convert`):** Post-processes the converted entity properties. This method can be overridden by subclasses to update the properties after conversion.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `entity`: `PositionServo` — The object that was converted.
- `entity_props`: `dict[str, Any]` — The dictionary of properties that was converted.
- `**kwargs`: `Any`

**Returns:** `dict[str, Any]` — The updated dictionary of properties.

**Implementation Details:**
- Key calls: `entity_props.update`, `MujocoActuator.create_servo(entity).to_dict`, `MujocoActuator.create_servo`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.adapters.multi_sim.EntityConverter._post_convert`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:408 (EntityConverter.convert)`

### Class `MujocoVelocityServoConverter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2523-L2535`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2523-L2535) | **Bases:** `MujocoActuatorConverter` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 0 test

Converts a velocity servo to the properties of the MuJoCo actuator realising it
(see `MujocoActuator.create_velocity_servo`).

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `entity_type` | `ClassVar[type[VelocityServo]]` | `VelocityServo` |  |

#### `MujocoVelocityServoConverter._post_convert`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2531-L2535`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2531-L2535) (5 LOC)

```python
def _post_convert(self, *, entity: VelocityServo, entity_props: dict[str, Any], **kwargs: Any) -> dict[str, Any]
```

**Explanation (Inherited from `semantic_digital_twin.adapters.multi_sim.EntityConverter._post_convert`):** Post-processes the converted entity properties. This method can be overridden by subclasses to update the properties after conversion.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `entity`: `VelocityServo` — The object that was converted.
- `entity_props`: `dict[str, Any]` — The dictionary of properties that was converted.
- `**kwargs`: `Any`

**Returns:** `dict[str, Any]` — The updated dictionary of properties.

**Implementation Details:**
- Key calls: `entity_props.update`, `MujocoActuator.create_velocity_servo(entity).to_dict`, `MujocoActuator.create_velocity_servo`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.adapters.multi_sim.EntityConverter._post_convert`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:408 (EntityConverter.convert)`

### Class `MujocoCameraConverter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2539-L2568`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2539-L2568) | **Bases:** `CameraConverter`, `ABC` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 3 test

Converts a camera to the properties of a MuJoCo camera.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `entity_type` | `ClassVar[type[MujocoCamera]]` | `MujocoCamera` |  |

#### `MujocoCameraConverter._post_convert`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2546-L2568`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2546-L2568) (23 LOC)

```python
def _post_convert(self, *, entity: MujocoCamera, entity_props: dict[str, Any], **kwargs: Any) -> dict[str, Any]
```

**Explanation (Inherited from `semantic_digital_twin.adapters.multi_sim.EntityConverter._post_convert`):** Post-processes the converted entity properties. This method can be overridden by subclasses to update the properties after conversion.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `entity`: `MujocoCamera` — The object that was converted.
- `entity_props`: `dict[str, Any]` — The dictionary of properties that was converted.
- `**kwargs`: `Any`

**Returns:** `dict[str, Any]` — The updated dictionary of properties.

**Implementation Details:**
- Key calls: `mujoco.mj_version`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.adapters.multi_sim.EntityConverter._post_convert`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:408 (EntityConverter.convert)`

### Class `MujocoLightConverter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2572-L2599`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2572-L2599) | **Bases:** `LightConverter`, `ABC` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

Converts a light to the properties of a MuJoCo light.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `entity_type` | `ClassVar[type[MujocoLight]]` | `MujocoLight` |  |

#### `MujocoLightConverter._post_convert`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2579-L2599`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2579-L2599) (21 LOC)

```python
def _post_convert(self, *, entity: MujocoLight, entity_props: dict[str, Any], **kwargs: Any) -> dict[str, Any]
```

**Explanation (Inherited from `semantic_digital_twin.adapters.multi_sim.EntityConverter._post_convert`):** Post-processes the converted entity properties. This method can be overridden by subclasses to update the properties after conversion.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `entity`: `MujocoLight` — The object that was converted.
- `entity_props`: `dict[str, Any]` — The dictionary of properties that was converted.
- `**kwargs`: `Any`

**Returns:** `dict[str, Any]` — The updated dictionary of properties.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.adapters.multi_sim.EntityConverter._post_convert`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:408 (EntityConverter.convert)`

### Class `MultiSimBuilder`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2603-L2814`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2603-L2814) | **Bases:** `ABC` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 0 test

A builder to build a world in the Multiverse simulator.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_world` | `World \| None` | `None` | The world to be built. |
| `element_names` | `SimulatorModelNames` | `field(init=False, default_factory=SimulatorModelNames)` | The name every entity of the last world built is built under. |

#### `MultiSimBuilder.build_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2620-L2679`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2620-L2679) (60 LOC)

```python
def build_world(self, world: World, file_path: str)
```

**Explanation:** Exports a `World` to a simulator model file at `file_path` with a companion `assets/` directory. To satisfy MuJoCo's rule that free joints (`Connection6DoF`) must attach directly to a top-level `world` body, it ensures a `world` root exists and reparents top-level `Connection6DoF` branches onto it, then initializes `SimulatorModelNames` and sequentially builds all bodies, regions, connections, and actuators between `_start_build` and `_end_build`.

**Contract (Docstring):** Builds the world in the simulator and saves it to a file.

**Parameters:**
- `world`: `World` — The world to be built.
- `file_path`: `str` — The file path to save the world to.

**Implementation Details:**
- Mutates state: `self._asset_folder_path`, `self._world`, `self.element_names`
- Key calls: `self._end_build`, `self._build_actuator`, `self._build_connection`, `self.build_region`, `self.build_body`, `self._start_build`, `SimulatorModelNames`, `len`, `self.world.modify_world`, `self.world.add_body` (+11 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 38)
- Polymorphic/dynamic production references: `coraplex/demos/coraplex_tracy_montessori_demo/mujoco_demo.py:73 (MujocoRunner.run)`, `coraplex/demos/coraplex_tracy_montessori_demo/rviz_demo.py:43 (RvizRunner.run)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4926 (MultiSim.__init__)`
- Test references: `test/coraplex_test/test_tracy_montessori_demo.py:55 (test_the_closed_pads_stay_clear_of_the_table_at_every_pieces_grasp)`, `test/semantic_digital_twin_test/test_adapters/test_mjcf.py:626 (test_the_simulation_places_a_mesh_where_the_world_does)`, `test/semantic_digital_twin_test/test_adapters/test_mujoco_differential_drive.py:137 (test_the_compiled_model_moves_the_base_along_x_and_y_and_about_z)`, `test/semantic_digital_twin_test/test_adapters/test_mujoco_differential_drive.py:155 (test_every_joint_the_base_moves_with_is_driven)`, `test/semantic_digital_twin_test/test_adapters/test_mujoco_differential_drive.py:167 (test_a_drive_without_servos_keeps_the_base_where_it_is_built)` (+33 more)

#### `MultiSimBuilder.build_body`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2681-L2701`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2681-L2701) (21 LOC)

```python
def build_body(self, body: Body)
```

**Explanation:** Builds a body in the simulator including its shapes.

**Parameters:**
- `body`: `Body` — The body to build.

**Implementation Details:**
- Key calls: `isinstance`, `self._build_camera`, `self._build_light`, `{id(s): s for s in body.visual.shapes + body.collision.shapes}.values`, `id`, `self._build_shape`, `self._build_body`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2668 (MultiSimBuilder.build_world)`

#### `MultiSimBuilder.build_region`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2703-L2713`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2703-L2713) (11 LOC)

```python
def build_region(self, region: Region)
```

**Explanation:** Builds a region in the simulator including its shapes.

**Parameters:**
- `region`: `Region` — The region to build.

**Implementation Details:**
- Key calls: `self._build_shape`, `self._build_region`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2671 (MultiSimBuilder.build_world)`

#### `MultiSimBuilder._start_build`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2716-L2722`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2716-L2722) (7 LOC)

```python
@abstractmethod
def _start_build(self, file_path: str)
```

**Explanation:** Starts the building process for the simulator.

**Parameters:**
- `file_path`: `str` — The file path to save the world to.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.adapters.multi_sim.MujocoBuilder._start_build`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2665 (MultiSimBuilder.build_world)`

#### `MultiSimBuilder._end_build`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2725-L2731`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2725-L2731) (7 LOC)

```python
@abstractmethod
def _end_build(self, file_path: str)
```

**Explanation:** Ends the building process for the simulator and saves the world to a file.

**Parameters:**
- `file_path`: `str` — The file path to save the world to.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.adapters.multi_sim.MujocoBuilder._end_build`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2679 (MultiSimBuilder.build_world)`

#### `MultiSimBuilder._build_body`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2734-L2740`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2734-L2740) (7 LOC)

```python
@abstractmethod
def _build_body(self, body: Body)
```

**Explanation:** Builds a body in the simulator.

**Parameters:**
- `body`: `Body` — The body to build.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.adapters.multi_sim.MujocoBuilder._build_body`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2687 (MultiSimBuilder.build_body)`

#### `MultiSimBuilder._build_region`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2743-L2749`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2743-L2749) (7 LOC)

```python
@abstractmethod
def _build_region(self, region: Region)
```

**Explanation:** Builds a region in the simulator.

**Parameters:**
- `region`: `Region` — The region to build.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.adapters.multi_sim.MujocoBuilder._build_region`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2709 (MultiSimBuilder.build_region)`

#### `MultiSimBuilder._build_shape`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2752-L2767`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2752-L2767) (16 LOC)

```python
@abstractmethod
def _build_shape(self, parent: Body | Region, shape: Shape, is_visible: bool, is_collidable: bool)
```

**Explanation:** Builds a shape in the simulator and attaches it to its parent body or region.

**Parameters:**
- `parent`: `Body | Region` — The parent body or region to attach the shape to.
- `shape`: `Shape` — The shape to build.
- `is_visible`: `bool` — Whether the shape is visible.
- `is_collidable`: `bool` — Whether the shape is collidable.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.adapters.multi_sim.MujocoBuilder._build_shape`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2691 (MultiSimBuilder.build_body)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2711 (MultiSimBuilder.build_region)`

#### `MultiSimBuilder._build_connection`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2770-L2776`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2770-L2776) (7 LOC)

```python
@abstractmethod
def _build_connection(self, connection: Connection)
```

**Explanation:** Builds a connection in the simulator.

**Parameters:**
- `connection`: `Connection` — The connection to build.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.adapters.multi_sim.MujocoBuilder._build_connection`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2674 (MultiSimBuilder.build_world)`

#### `MultiSimBuilder._build_actuator`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2779-L2785`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2779-L2785) (7 LOC)

```python
@abstractmethod
def _build_actuator(self, actuator: Actuator)
```

**Explanation:** Builds an actuator in the simulator.

**Parameters:**
- `actuator`: `Actuator` — The actuator to build.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.adapters.multi_sim.MujocoBuilder._build_actuator`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2677 (MultiSimBuilder.build_world)`

#### `MultiSimBuilder._build_camera`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2788-L2794`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2788-L2794) (7 LOC)

```python
@abstractmethod
def _build_camera(self, camera: MultiSimCamera)
```

**Explanation:** Builds a camera in the simulator.

**Parameters:**
- `camera`: `MultiSimCamera` — The camera to build.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.adapters.multi_sim.MujocoBuilder._build_camera`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2699 (MultiSimBuilder.build_body)`

#### `MultiSimBuilder._build_light`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2797-L2803`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2797-L2803) (7 LOC)

```python
@abstractmethod
def _build_light(self, light: MultiSimLight)
```

**Explanation:** Builds a light in the simulator.

**Parameters:**
- `light`: `MultiSimLight` — The light to build.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.adapters.multi_sim.MujocoBuilder._build_light`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2701 (MultiSimBuilder.build_body)`

#### `MultiSimBuilder.asset_folder_path`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2806-L2810`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2806-L2810) (5 LOC)

```python
@property
def asset_folder_path(self) -> str
```

**Explanation:** The default file path to save the world to.

**Returns:** `str` — Returns `self._asset_folder_path`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2633 (MultiSimBuilder.build_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2632 (MultiSimBuilder.build_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:3071 (MujocoBuilder._asset_file_path_for)`

#### `MultiSimBuilder.world`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2813-L2814`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2813-L2814) (2 LOC)

```python
@property
def world(self) -> World
```

**Explanation:** Read-only property returning the `World` instance currently bound to this `MultiSimBuilder` (`self._world`).

**Returns:** `World`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (22 sites) (cross-pkg: 0, intra-pkg: 22, dynamic: 17, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2662 (MultiSimBuilder.build_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2657 (MultiSimBuilder.build_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2654 (MultiSimBuilder.build_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2652 (MultiSimBuilder.build_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2647 (MultiSimBuilder.build_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2645 (MultiSimBuilder.build_world)` (+16 more)

### Class `WavefrontCopy`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2818-L2832`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2818-L2832) | **Decorators:** `@dataclass` | **Class references:** 3 prod, 0 test

An .obj copy of a mesh file MuJoCo cannot read.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `mesh_file_path` | `str` | *(required)* | The copy. |
| `texture_file_path` | `str \| None` | *(required)* | The image the copy is textured with, written beside it, or `None` for an untextured mesh. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MujocoBuilder`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2836-L3583`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2836-L3583) | **Bases:** `MultiSimBuilder` | **Decorators:** `@dataclass` | **Class references:** 6 prod, 49 test

A builder to build a world in the Mujoco simulator.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `spec` | `mujoco.MjSpec` | `field(default=mujoco.MjSpec())` |  |
| `minimum_mass` | `float` | `0.001` | The mass, in kilograms, every body weighs at least, so that a frame without an inertial or a shape can still move. |
| `minimum_inertia` | `float` | `1e-06` | The moment of inertia, in kilogram square metres, every body has at least about each of its principal axes. |
| `planar_thickness_epsilon` | `float` | `0.0001` | Below this thickness (in meters, measured along a mesh's own best-fit-plane normal), a mesh is treated as near-planar for `_thicken_if_near_planar`. |
| `_thickened_mesh_paths` | `dict[str, str]` | `field(default_factory=dict, init=False, repr=False)` | Memoizes `_thicken_if_near_planar` by input path, so a mesh referenced by many geoms (e.g. a screw reused across a whole object) is only loaded and checked once instead of once per reference. |
| `_wavefront_copies` | `dict[str, WavefrontCopy]` | `field(default_factory=dict, init=False, repr=False)` | Memoizes `_wavefront_copy_of` by input path, so a mesh referenced by many geoms is copied, and its texture registered, once. |

#### `MujocoBuilder._start_build`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2878-L2888`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2878-L2888) (11 LOC)

```python
def _start_build(self, file_path: str)
```

**Explanation (Inherited from `semantic_digital_twin.adapters.multi_sim.MultiSimBuilder._start_build`):** Starts the building process for the simulator.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `file_path`: `str` — The file path to save the world to.

**Implementation Details:**
- Mutates state: `self._thickened_mesh_paths`, `self.spec`
- Key calls: `mujoco.MjSpec`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.multi_sim.MultiSimBuilder._start_build) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.multi_sim.MultiSimBuilder._start_build`

#### `MujocoBuilder._end_build`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2890-L2937`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2890-L2937) (48 LOC)

```python
def _end_build(self, file_path: str)
```

**Explanation:** Finalizes a MuJoCo build by adding contact exclusions, equalities, and tendons, compiling `self.spec`, and exporting XML to `file_path`. It then post-processes the XML tree to configure `<compiler>` inertia attributes (`inertiafromgeom='auto'`, `balanceinertia='true'`, mass/inertia bounds), write explicit `<inertial>` tags for non-zero mass bodies, restore `<material texture=...>` attributes, and emit a `home` `<keyframe>` with initial `qpos`.

**Inherited Contract (`semantic_digital_twin.adapters.multi_sim.MultiSimBuilder._end_build`):** Ends the building process for the simulator and saves the world to a file.

**Parameters:**
- `file_path`: `str` — The file path to save the world to.

**Implementation Details:**
- Key calls: `tree.write`, `key_element.set`, `' '.join`, `map`, `MujocoConnectionJoints.of(body.parent_connection, self.world, self.element_names).home_joint_positions`, `MujocoConnectionJoints.of`, `ET.SubElement`, `enumerate`, `root.findall`, `material_element.set` (+15 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.multi_sim.MultiSimBuilder._end_build) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.multi_sim.MultiSimBuilder._end_build`

#### `MujocoBuilder._build_body`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2939-L2946`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2939-L2946) (8 LOC)

```python
def _build_body(self, body: Body)
```

**Explanation (Inherited from `semantic_digital_twin.adapters.multi_sim.MultiSimBuilder._build_body`):** Builds a body in the simulator.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `body`: `Body` — The body to build.

**Implementation Details:**
- Key calls: `self._build_mujoco_body`, `body.get_simulator_property_of_type`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.multi_sim.MultiSimBuilder._build_body) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.multi_sim.MultiSimBuilder._build_body`

#### `MujocoBuilder._build_region`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2948-L2949`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2948-L2949) (2 LOC)

```python
def _build_region(self, region: Region)
```

**Explanation (Inherited from `semantic_digital_twin.adapters.multi_sim.MultiSimBuilder._build_region`):** Builds a region in the simulator.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `region`: `Region` — The region to build.

**Implementation Details:**
- Key calls: `self._build_mujoco_body`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.multi_sim.MultiSimBuilder._build_region) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.multi_sim.MultiSimBuilder._build_region`

#### `MujocoBuilder._build_shape`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L2951-L3005`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L2951-L3005) (55 LOC)

```python
def _build_shape(self, parent: Body | Region, shape: Shape, is_visible: bool, is_collidable: bool)
```

**Explanation:** Converts a `Shape` into a MuJoCo geom attached to `parent`'s body spec via `MujocoGeomConverter.convert`. It handles mesh asset conversion via `_parse_geom` or primitive texture material registration, merges `ContactParameters` (`friction`, `condim`, `solref`, `solimp`) and `MujocoGeom` properties (preserving cleared contact masks for visual-only geoms), and converts zero-thickness boxes into `mjGEOM_PLANE`.

**Inherited Contract (`semantic_digital_twin.adapters.multi_sim.MultiSimBuilder._build_shape`):** Builds a shape in the simulator and attaches it to its parent body or region.

**Parameters:**
- `parent`: `Body | Region` — The parent body or region to attach the shape to.
- `shape`: `Shape` — The shape to build.
- `is_visible`: `bool` — Whether the shape is visible.
- `is_collidable`: `bool` — Whether the shape is collidable.

**Implementation Details:**
- Key calls: `MujocoEntityNotFoundError`, `parent_body_spec.add_geom`, `mujoco_geom.to_dict`, `mujoco_geom_props.pop`, `geom_props.update`, `shape.get_simulator_property_of_type`, `contact.friction.to_list`, `MujocoContactDimensionality.from_friction`, `contact.stiffness.to_list`, `contact.impedance.to_list` (+7 more)
- Raises: `MujocoEntityNotFoundError`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.multi_sim.MultiSimBuilder._build_shape) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.multi_sim.MultiSimBuilder._build_shape`

#### `MujocoBuilder._create_stl_from_dae_mesh`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L3007-L3021`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L3007-L3021) (15 LOC)

```python
def _create_stl_from_dae_mesh(self, original_mesh_file_path: str, stl_file_path: str)
```

**Explanation:** Creates an .stl mesh at the location specified by stl_file_path from the original .dae mesh.

**Parameters:**
- `original_mesh_file_path`: `str` — filepath to the original .dae mesh
- `stl_file_path`: `str` — filepath to save the new .stl mesh to

**Implementation Details:**
- Key calls: `trimesh_mesh.export`, `trimesh.load`, `logger.info`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:3203 (MujocoBuilder._parse_geom)`

#### `MujocoBuilder._wavefront_copy_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L3023-L3054`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L3023-L3054) (32 LOC)

```python
def _wavefront_copy_of(self, mesh_file_path: str) -> WavefrontCopy
```

**Explanation:** Exports a mesh format MuJoCo cannot read directly (such as `.glb`) to a cached Wavefront `.obj` copy with accompanying `.mtl` and texture image files inside the build asset folder using `trimesh.exchange.obj.export_obj`. Results are memoized in `self._wavefront_copies` as `WavefrontCopy` records.

**Contract (Docstring):** Writes an .obj copy of a mesh file MuJoCo cannot read into the asset folder,
with its material and texture image beside it.

**Parameters:**
- `mesh_file_path`: `str` — The mesh file to copy.

**Returns:** `WavefrontCopy` — The copy.

**Implementation Details:**
- Key calls: `WavefrontCopy`, `str`, `resource_name.endswith`, `resources.items`, `(copy_file_path.parent / resource_name).write_bytes`, `copy_file_path.write_text`, `trimesh.exchange.obj.export_obj`, `trimesh.load`, `copy_file_path.with_suffix`, `Path` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:3209 (MujocoBuilder._parse_geom)`

#### `MujocoBuilder._asset_file_path_for`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L3056-L3074`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L3056-L3074) (19 LOC)

```python
def _asset_file_path_for(self, source_file_path: str, suffix: str) -> str
```

**Explanation:** The path in the asset folder that a file derived from a source mesh is written
to, distinct for every source file so that meshes sharing a file name never
overwrite or reuse each other's derived files.

**Parameters:**
- `source_file_path`: `str` — The mesh the file is derived from.
- `suffix`: `str` — The text replacing the source file's extension, such as `".stl"`.

**Returns:** `str` — The path, whose directory exists.

**Implementation Details:**
- Key calls: `os.makedirs`, `os.path.dirname`, `os.path.join`, `source_without_extension.lstrip`, `os.path.splitext`, `os.path.abspath`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:3034 (MujocoBuilder._wavefront_copy_of)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:3155 (MujocoBuilder._thicken_if_near_planar)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:3198 (MujocoBuilder._parse_geom)`

#### `MujocoBuilder._mesh_name_for`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L3076-L3115`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L3076-L3115) (40 LOC)

```python
def _mesh_name_for(self, *, mesh_file_path: str, mesh_scale: list[float], file_T_mesh: HomogeneousTransformationMatrix) -> str
```

**Explanation:** Returns a unique MuJoCo mesh asset name for `(mesh_file_path, mesh_scale, file_T_mesh)`, reusing an existing `self.spec.meshes` entry if file path, scale, `refpos`, and `refquat` all match. Otherwise it derives a collision-free name from the basename and scale, registers the mesh on `self.spec`, and sets its reference pose.

**Contract (Docstring):** The name of the mesh asset for a mesh file at a scale and in a frame of its
file, adding the asset to the spec if no geom used this file so yet.

**Parameters:**
- `mesh_file_path`: `str` — The mesh file MuJoCo loads.
- `mesh_scale`: `list[float]` — The scale along x, y and z.
- `file_T_mesh`: `HomogeneousTransformationMatrix` — The mesh's own frame in its file, see `semantic_digital_twin.world_description.geometry.Mesh.file_T_mesh`.

**Returns:** `str` — The name, unique to this file, scale and frame.

**Implementation Details:**
- Key calls: `self.spec.add_mesh`, `len`, `numpy.allclose`, `'_'.join`, `map`, `os.path.splitext`, `os.path.basename`, `mujoco.mju_mat2Quat`, `file_T_mesh_matrix[:3, :3].flatten`, `numpy.zeros` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:3216 (MujocoBuilder._parse_geom)`

#### `MujocoBuilder._thicken_if_near_planar`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L3117-L3180`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L3117-L3180) (64 LOC)

```python
def _thicken_if_near_planar(self, mesh_file_path: str) -> str
```

**Explanation:** Prevents MuJoCo convex-hull compilation failures on coplanar/single-sheet CAD meshes by computing vertex thickness along the smallest SVD singular vector. If thickness is at or below `self.planar_thickness_epsilon`, it duplicates and offsets vertices along both sides of the plane normal by `max(planar_thickness_epsilon, extent * 1e-5) / 2`, exports a thickened `.stl` into the asset folder, and caches the path.

**Contract (Docstring):** MuJoCo cannot compute a convex hull for a mesh whose vertices are (near-)
exactly coplanar - a flat, effectively two-dimensional panel with no enclosed
volume - and raises "mesh ... has coplanar vertices, cannot compute convex
hull" rather than compiling. Real CAD furniture sometimes ships geometry this
way (a door or cover modelled as a single-sided sheet).

MuJoCo hulls a mesh's vertex positions, not its exact topology, so the fix does
not need to close the mesh into a topological solid: duplicating every vertex
and offsetting the two copies apart by a small epsilon along the panel's own
normal already gives MuJoCo a non-degenerate point cloud to hull, invisibly
(the offset is a fraction of a millimeter for real furniture-scale meshes).

The offset is scaled to the mesh's own extent (floored at
`planar_thickness_epsilon`): STL's float32 export loses precision at large
enough coordinate magnitudes, so a mesh authored at a much larger scale than
typical furniture (seen on one real ArtVIP object, tens of thousands of units
across) needs a correspondingly larger absolute offset to remain distinguishable
from zero once exported.

**Parameters:**
- `mesh_file_path`: `str` — The mesh file to check.

**Returns:** `str` — `mesh_file_path` unchanged if it already has meaningful thickness, otherwise the path to a thickened copy written into the asset folder.

**Implementation Details:**
- Key calls: `thickened.export`, `trimesh.Trimesh`, `numpy.concatenate`, `len`, `max`, `numpy.linalg.norm`, `trimesh_mesh.vertices.max`, `trimesh_mesh.vertices.min`, `self._asset_file_path_for`, `projections.max` (+4 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:3213 (MujocoBuilder._parse_geom)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_multi_sim.py:1419 (test_thicken_if_near_planar_regenerates_instead_of_reusing_a_stale_file)`

#### `MujocoBuilder._parse_geom`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L3182-L3225`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L3182-L3225) (44 LOC)

```python
def _parse_geom(self, geom_props: dict[str, Any]) -> bool
```

**Explanation:** Prepares a mesh geom's properties dictionary for `add_geom` by converting `.dae` files to `.stl` (`_create_stl_from_dae_mesh`), `.glb` files to `.obj` plus textures (`_wavefront_copy_of`), and near-planar meshes to thickened `.stl` (`_thicken_if_near_planar`). It then registers the mesh asset via `_mesh_name_for` and any texture via `_register_texture_material`, populating `geom_props['meshname']` and optional `geom_props['material']`.

**Contract (Docstring):** Parses the geometry properties for a mesh geom. Adds the mesh to the spec if it doesn't exist.

**Parameters:**
- `geom_props`: `dict[str, Any]` — The geometry properties to parse.

**Returns:** `bool` — True if the mesh was parsed successfully, False otherwise.

**Implementation Details:**
- Key calls: `isinstance`, `self._register_texture_material`, `self._mesh_name_for`, `self._thicken_if_near_planar`, `self._wavefront_copy_of`, `geom_props.pop`, `self._asset_file_path_for`, `os.path.exists`, `self._create_stl_from_dae_mesh`, `Path(mesh_file_path).suffix.removeprefix('.').lower` (+5 more)
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2963 (MujocoBuilder._build_shape)`

#### `MujocoBuilder._register_texture_material`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L3227-L3282`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L3227-L3282) (56 LOC)

```python
def _register_texture_material(self, texture_file_path: str, texture_repeat: tuple[float, float]=(1.0, 1.0), texture_uniform: bool=False) -> str
```

**Explanation:** Registers a 2D MuJoCo texture and corresponding material in `self.spec` if not already present and the file exists on disk. To avoid basename collisions across datasets like RoboCasa, it suffixes the texture/material names with an 8-character MD5 hash of the absolute file path, configures `texrepeat` and `texuniform`, and returns the material name.

**Contract (Docstring):** Registers a texture and a material referencing it in the spec, unless a texture or
material of the same derived name is already registered.

RoboCasa's asset pipeline reuses generic texture basenames (e.g. "T_BC001.png")
across many unrelated fixtures' own distinct texture files, so the basename alone is
not a valid dedup/uniqueness key: two different fixtures' textures with the same
basename would otherwise collide onto whichever one was registered first. Suffixing
with a hash of the full path keeps the same file deduplicated (reused) while keeping
different files (even same basename) distinct.

**Parameters:**
- `texture_file_path`: `str` — The texture image's file path.
- `texture_repeat`: `tuple[float, float]` = `(1.0, 1.0)` — How many times the texture tiles across the surface.
- `texture_uniform`: `bool` = `False` — Whether the texture is scaled uniformly across the surface.

**Returns:** `str` — The name of the material referencing the texture, to set on a geom's "material" property. Returned even if the texture file does not exist on disk (the geom is still given a material name, just one with no actual texture registered).

**Implementation Details:**
- Key calls: `os.path.exists`, `self.spec.add_texture`, `self.spec.add_material`, `list`, `range`, `len`, `material_name.startswith`, `os.path.splitext`, `os.path.basename`, `hashlib.md5(os.path.abspath(texture_file_path).encode()).hexdigest` (+3 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2973 (MujocoBuilder._build_shape)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:3222 (MujocoBuilder._parse_geom)`

#### `MujocoBuilder._build_connection`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L3284-L3287`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L3284-L3287) (4 LOC)

```python
def _build_connection(self, connection: Connection)
```

**Explanation (Inherited from `semantic_digital_twin.adapters.multi_sim.MultiSimBuilder._build_connection`):** Builds a connection in the simulator.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `connection`: `Connection` — The connection to build.

**Implementation Details:**
- Key calls: `MujocoConnectionJoints.of(connection, self.world, self.element_names).build`, `MujocoConnectionJoints.of`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.multi_sim.MultiSimBuilder._build_connection) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.multi_sim.MultiSimBuilder._build_connection`

#### `MujocoBuilder._build_actuator`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L3289-L3295`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L3289-L3295) (7 LOC)

```python
def _build_actuator(self, actuator: Actuator)
```

**Explanation (Inherited from `semantic_digital_twin.adapters.multi_sim.MultiSimBuilder._build_actuator`):** Builds an actuator in the simulator.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `actuator`: `Actuator` — The actuator to build.

**Implementation Details:**
- Key calls: `self._add_actuator`, `self.element_names.of`, `self._transmission_for_degree_of_freedom`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.multi_sim.MultiSimBuilder._build_actuator) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.multi_sim.MultiSimBuilder._build_actuator`

#### `MujocoBuilder.build_actuator_on_joint`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L3297-L3315`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L3297-L3315) (19 LOC)

```python
def build_actuator_on_joint(self, actuator: Actuator, name: str, joint_name: str) -> None
```

**Explanation:** Add a MuJoCo actuator working like one of the world's actuators on another
joint.

**Parameters:**
- `actuator`: `Actuator` — The actuator of the world whose kind and gains it takes.
- `name`: `str` — The name of the MuJoCo actuator.
- `joint_name`: `str` — The joint it drives.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._add_actuator`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2455 (MujocoDifferentialDriveJoints.build)`

#### `MujocoBuilder._add_actuator`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L3317-L3336`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L3317-L3336) (20 LOC)

```python
def _add_actuator(self, actuator: Actuator, name: str, transmission: dict[str, Any]) -> None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `actuator`: `Actuator` — The actuator of the world whose kind and gains the MuJoCo actuator takes.
- `name`: `str` — The name of the MuJoCo actuator.
- `transmission`: `dict[str, Any]` — What the MuJoCo actuator drives.

**Returns:** `None`

**Implementation Details:**
- Key calls: `MujocoEntityNotFoundError`, `self.spec.add_actuator`, `actuator_props.update`, `actuator_props.pop`, `MujocoActuatorConverter.convert`
- Raises: `MujocoEntityNotFoundError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:3291 (MujocoBuilder._build_actuator)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:3308 (MujocoBuilder.build_actuator_on_joint)`

#### `MujocoBuilder._transmission_for_degree_of_freedom`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L3338-L3373`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L3338-L3373) (36 LOC)

```python
def _transmission_for_degree_of_freedom(self, degree_of_freedom: DegreeOfFreedom) -> dict[str, Any]
```

**Explanation:** Determines the MuJoCo actuator transmission target and type for a `DegreeOfFreedom`. If no connection owns the DoF, it returns a tendon transmission (`mjTRN_TENDON`) targeting the DoF's name; otherwise it resolves the joint name via `MujocoConnectionJoints`, verifies the joint exists in `self.spec` (raising `MujocoEntityNotFoundError` if missing), and returns a `mjTRN_JOINT` transmission.

**Parameters:**
- `degree_of_freedom`: `DegreeOfFreedom` — The degree of freedom an actuator drives.

**Returns:** `dict[str, Any]` — The actuator's transmission properties: the joint moving that degree of freedom, or the tendon of its name if no joint does.

**Implementation Details:**
- Key calls: `MujocoEntityNotFoundError`, `self._find_entity`, `MujocoConnectionJoints.of(connection, self.world, self.element_names).joint_name_of`, `MujocoConnectionJoints.of`, `next`, `any`
- Raises: `MujocoEntityNotFoundError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:3294 (MujocoBuilder._build_actuator)`

#### `MujocoBuilder._build_camera`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L3375-L3385`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L3375-L3385) (11 LOC)

```python
def _build_camera(self, camera: MultiSimCamera)
```

**Explanation (Inherited from `semantic_digital_twin.adapters.multi_sim.MultiSimBuilder._build_camera`):** Builds a camera in the simulator.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `camera`: `MultiSimCamera` — The camera to build.

**Implementation Details:**
- Key calls: `MujocoEntityNotFoundError`, `self.body_spec_of(camera.body).add_camera`, `self.body_spec_of`, `camera_props.pop`, `MujocoCameraConverter.convert`
- Raises: `MujocoEntityNotFoundError`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.multi_sim.MultiSimBuilder._build_camera) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.multi_sim.MultiSimBuilder._build_camera`

#### `MujocoBuilder._build_light`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L3387-L3402`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L3387-L3402) (16 LOC)

```python
def _build_light(self, light: MultiSimLight)
```

**Explanation:** Builds a light in the Mujoco spec, attached to its parent body.

**Parameters:**
- `light`: `MultiSimLight` — The light to build.

**Implementation Details:**
- Key calls: `MujocoEntityNotFoundError`, `self.body_spec_of(light.body).add_light`, `self.body_spec_of`, `light_props.pop`, `MujocoLightConverter.convert`
- Raises: `MujocoEntityNotFoundError`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.multi_sim.MultiSimBuilder._build_light) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.multi_sim.MultiSimBuilder._build_light`

#### `MujocoBuilder._build_mujoco_body`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L3404-L3435`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L3404-L3435) (32 LOC)

```python
def _build_mujoco_body(self, entity: KinematicStructureEntity, additional_properties: dict[str, Any] | None=None)
```

**Explanation:** Creates a MuJoCo body element under its parent body in `self.spec` for any non-root `KinematicStructureEntity` (including `Region`s, which MuJoCo represents as bodies). It converts pose/inertia properties via `MujocoKinematicStructureEntityConverter`, merges caller-supplied `additional_properties` and optional `MujocoBody.motion_capture` (`mocap`), and raises `MujocoEntityNotFoundError` if `add_body` fails.

**Contract (Docstring):** Builds a kinematic structure entity as a body in the Mujoco spec: MuJoCo has no
regions, so a region is a body like any other.

**Parameters:**
- `entity`: `KinematicStructureEntity` — The entity to build.
- `additional_properties`: `dict[str, Any] | None` = `None` — Properties only one kind of entity carries, such as a body's gravity compensation, merged in by the caller that knows its kind.

**Implementation Details:**
- Key calls: `MujocoEntityNotFoundError`, `self.body_spec_of(entity.parent_connection.parent).add_body`, `self.body_spec_of`, `entity.get_simulator_property_of_type`, `body_props.update`, `MujocoKinematicStructureEntityConverter.convert`, `self.element_names.of`
- Raises: `MujocoEntityNotFoundError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2944 (MujocoBuilder._build_body)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2949 (MujocoBuilder._build_region)`

#### `MujocoBuilder._build_contact_exclusions`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L3437-L3461`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L3437-L3461) (25 LOC)

```python
def _build_contact_exclusions(self)
```

**Explanation:** Translates `self.world.collision_manager.ignore_collision_rules` into MuJoCo contact exclusions so overlapping adjacent robot links do not jam joints. It updates each rule against `self.world` and invokes `_exclude_robot_contact` for allowed collision pairs and allowed collision bodies, restricting exclusions to body pairs belonging to the same robot.

**Contract (Docstring):** Tell MuJoCo which pairs of a robot's own bodies never to check for contact: the
pairs the world's own collision rules allow to collide.

A description's neighbouring links overlap where they meet, so two links left
to collide hold the joint between them still with the very contact the rules
exist to ignore, and no servo can drive it. Only pairs within one robot are
excluded: a rule excusing two other bodies says the planner need not check
them, not that they pass through each other.

**Implementation Details:**
- Key calls: `rule.update`, `self._exclude_robot_contact`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2891 (MujocoBuilder._end_build)`

#### `MujocoBuilder._exclude_robot_contact`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L3463-L3490`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L3463-L3490) (28 LOC)

```python
def _exclude_robot_contact(self, body_a: Body, body_b: Body, body_to_robot: dict[Body, Any], excluded: set[tuple[str, str]]) -> None
```

**Explanation:** Adds a MuJoCo `<exclude>` contact pair between `body_a` and `body_b` if they are distinct, belong to the same robot in `body_to_robot`, and their sorted spec-name pair has not already been recorded in `excluded`.

**Contract (Docstring):** Exclude one pair from contact checking if both bodies belong to the same robot
and the pair was not excluded yet.

**Parameters:**
- `body_a`: `Body` — One of the two bodies.
- `body_b`: `Body` — The other.
- `body_to_robot`: `dict[Body, Any]` — Which robot each body belongs to, if any.
- `excluded`: `set[tuple[str, str]]` — The pairs excluded so far, extended in place.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.exclude_contact`, `excluded.add`, `tuple`, `sorted`, `self.body_spec_of`, `body_to_robot.get`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:3461 (MujocoBuilder._build_contact_exclusions)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:3453 (MujocoBuilder._build_contact_exclusions)`

#### `MujocoBuilder.exclude_contact`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L3492-L3500`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L3492-L3500) (9 LOC)

```python
def exclude_contact(self, body_a: Body, body_b: Body) -> None
```

**Explanation:** Tell MuJoCo never to check the two bodies for contact with each other.

**Parameters:**
- `body_a`: `Body` — One of the two bodies.
- `body_b`: `Body` — The other.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.spec.add_exclude`, `'_'.join`, `sorted`, `self.body_spec_of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2278 (MujocoWheeledDriveJoints.build)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:3490 (MujocoBuilder._exclude_robot_contact)`

#### `MujocoBuilder._build_equalities`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L3502-L3513`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L3502-L3513) (12 LOC)

```python
def _build_equalities(self)
```

**Explanation:** Builds all equalities in the Mujoco spec.

**Implementation Details:**
- Key calls: `isinstance`, `self.spec.add_equality`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2892 (MujocoBuilder._end_build)`

#### `MujocoBuilder._build_tendons`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L3515-L3550`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L3515-L3550) (36 LOC)

```python
def _build_tendons(self)
```

**Explanation:** Iterates over `MujocoTendon` entries in `self.world.simulator_additional_properties` and adds matching `MjsTendon` definitions to `self.spec`. It copies force limits, armature, version-aware damping/stiffness, solver parameters, spring length, visual attributes, and wraps every coupled joint via `tendon.wrap_joint(joint_name, joint_coef)`.

**Contract (Docstring):** Builds all tendons in the Mujoco spec.

**Implementation Details:**
- Key calls: `isinstance`, `self.spec.add_tendon`, `mujoco.mj_version`, `mujoco_tendon.rgba.to_rgba`, `mujoco_tendon.joints.items`, `tendon.wrap_joint`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2893 (MujocoBuilder._end_build)`

#### `MujocoBuilder.body_spec_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L3552-L3565`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L3552-L3565) (14 LOC)

```python
def body_spec_of(self, entity: KinematicStructureEntity) -> mujoco.MjsBody
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `entity`: `KinematicStructureEntity` — An entity already built into the model.

**Returns:** `mujoco.MjsBody` — The body the entity is built as.

**Implementation Details:**
- Key calls: `MujocoEntityNotFoundError`, `self._find_entity`, `self.element_names.of`
- Raises: `MujocoEntityNotFoundError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (8 sites) (cross-pkg: 0, intra-pkg: 8, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2044 (MujocoSingleJoint.build)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2264 (MujocoWheeledDriveJoints.build)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2961 (MujocoBuilder._build_shape)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:3379 (MujocoBuilder._build_camera)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:3396 (MujocoBuilder._build_light)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:3427 (MujocoBuilder._build_mujoco_body)` (+2 more)

#### `MujocoBuilder._find_entity`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L3567-L3583`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L3567-L3583) (17 LOC)

```python
def _find_entity(self, entity_type: mujoco.mjtObj, entity_name: str) -> mujoco.MjsBody | mujoco.MjsGeom | mujoco.MjsJoint | mujoco.MjsSite | None
```

**Explanation:** Finds an entity in the Mujoco spec by its type and name.

**Parameters:**
- `entity_type`: `mujoco.mjtObj` — The type of the entity.
- `entity_name`: `str` — The name of the entity.

**Returns:** `mujoco.MjsBody | mujoco.MjsGeom | mujoco.MjsJoint | mujoco.MjsSite | None` — The entity if found, None otherwise.

**Implementation Details:**
- Key calls: `mujoco.mj_version`, `self.spec.__getattribute__(entity_type_str)`, `self.spec.__getattribute__`, `self.spec.__getattribute__(f'find_{entity_type_str}')`, `entity_type.name.replace('mjOBJ_', '').lower`, `entity_type.name.replace`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:3362 (MujocoBuilder._transmission_for_degree_of_freedom)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:3558 (MujocoBuilder.body_spec_of)`

### Class `EntitySpawner`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L3587-L3637`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L3587-L3637) | **Bases:** `ABC` | **Decorators:** `@dataclass` | **Class references:** 6 prod, 0 test

A spawner to spawn a WorldEntity object in the Multiverse simulator.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `entity_type` | `ClassVar[type[Any]]` | `Any` | The type of the entity to spawn. |
| `element_names` | `SimulatorModelNames` | `field(kw_only=True)` | The name every entity is spawned under, shared with the model it is spawned into. |

#### `EntitySpawner.spawn`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L3603-L3626`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L3603-L3626) (24 LOC)

```python
@classmethod
def spawn(cls, simulator: BaseSimulator, entity: entity_type, element_names: SimulatorModelNames) -> bool
```

**Explanation:** Spawns a WorldEntity object in the Multiverse simulator.

**Parameters:**
- `simulator`: `BaseSimulator` — The Multiverse simulator to spawn the entity in.
- `entity`: `entity_type` — The WorldEntity object to spawn.
- `element_names`: `SimulatorModelNames` — The name every entity is spawned under, shared with the model it is spawned into.

**Returns:** `bool` — True if the entity was spawned successfully, False otherwise.

**Implementation Details:**
- Key calls: `NotImplementedError`, `type`, `recursive_subclasses`, `inspect.isabstract`, `subclass(element_names=element_names)._spawn`, `subclass`
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 0)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4176 (MultiSimSynchronizer.on_model_change)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4169 (MultiSimSynchronizer.on_model_change)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4162 (MultiSimSynchronizer.on_model_change)`

#### `EntitySpawner._spawn`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L3629-L3637`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L3629-L3637) (9 LOC)

```python
@abstractmethod
def _spawn(self, simulator: BaseSimulator, entity: Any) -> bool
```

**Explanation:** The actual spawning method to be implemented by subclasses.

**Parameters:**
- `simulator`: `BaseSimulator` — The Multiverse simulator to spawn the entity in.
- `entity`: `Any` — The WorldEntity object to spawn.

**Returns:** `bool` — True if the entity was spawned successfully, False otherwise.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `semantic_digital_twin.adapters.multi_sim.KinematicStructureEntitySpawner._spawn`, `semantic_digital_twin.adapters.multi_sim.ConnectionSpawner._spawn`, `semantic_digital_twin.adapters.multi_sim.ActuatorSpawner._spawn`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:3625 (EntitySpawner.spawn)`

### Class `KinematicStructureEntitySpawner`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L3641-L3714`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L3641-L3714) | **Bases:** `EntitySpawner` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 0 test

A spawner to spawn a KinematicStructureEntity object in the Multiverse simulator.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `entity_type` | `ClassVar[type[KinematicStructureEntity]]` | `KinematicStructureEntity` | The type of the entity to spawn. |

#### `KinematicStructureEntitySpawner._spawn`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L3651-L3664`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L3651-L3664) (14 LOC)

```python
def _spawn(self, simulator: BaseSimulator, entity: KinematicStructureEntity) -> bool
```

**Explanation:** Spawns a KinematicStructureEntity object in the Multiverse simulator including its shapes.

**Parameters:**
- `simulator`: `BaseSimulator` — The Multiverse simulator to spawn the entity in.
- `entity`: `KinematicStructureEntity` — The KinematicStructureEntity object to spawn.

**Returns:** `bool` — True if the entity and its shapes were spawned successfully, False otherwise.

**Implementation Details:**
- Key calls: `self._spawn_kinematic_structure_entity`, `self._spawn_shapes`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.adapters.multi_sim.EntitySpawner._spawn`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:3625 (EntitySpawner.spawn)`

#### `KinematicStructureEntitySpawner._spawn_kinematic_structure_entity`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L3667-L3678`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L3667-L3678) (12 LOC)

```python
@abstractmethod
def _spawn_kinematic_structure_entity(self, simulator: BaseSimulator, entity: KinematicStructureEntity) -> bool
```

**Explanation:** Spawns a KinematicStructureEntity object in the Multiverse simulator.

**Parameters:**
- `simulator`: `BaseSimulator` — The Multiverse simulator to spawn the entity in.
- `entity`: `KinematicStructureEntity` — The KinematicStructureEntity object to spawn.

**Returns:** `bool` — True if the entity was spawned successfully, False otherwise.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.adapters.multi_sim.MujocoKinematicStructureEntitySpawner._spawn_kinematic_structure_entity`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:3662 (KinematicStructureEntitySpawner._spawn)`

#### `KinematicStructureEntitySpawner._spawn_shapes`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L3681-L3692`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L3681-L3692) (12 LOC)

```python
@abstractmethod
def _spawn_shapes(self, simulator: BaseSimulator, entity: KinematicStructureEntity) -> bool
```

**Explanation:** Spawns the shapes of a KinematicStructureEntity object in the Multiverse simulator.

**Parameters:**
- `simulator`: `BaseSimulator` — The Multiverse simulator to spawn the shapes in.
- `entity`: `KinematicStructureEntity` — The KinematicStructureEntity object whose shapes to spawn.

**Returns:** `bool` — True if all shapes were spawned successfully, False otherwise.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.adapters.multi_sim.BodySpawner._spawn_shapes`, `semantic_digital_twin.adapters.multi_sim.RegionSpawner._spawn_shapes`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:3664 (KinematicStructureEntitySpawner._spawn)`

#### `KinematicStructureEntitySpawner._spawn_shape`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L3695-L3714`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L3695-L3714) (20 LOC)

```python
@abstractmethod
def _spawn_shape(self, parent: Body | Region, simulator: BaseSimulator, shape: Shape, visible: bool, collidable: bool) -> bool
```

**Explanation:** Spawns a shape in the Multiverse simulator and attaches it to its parent body or region.

**Parameters:**
- `parent`: `Body | Region` — The parent body or region to attach the shape to.
- `simulator`: `BaseSimulator` — The Multiverse simulator to spawn the shape in.
- `shape`: `Shape` — The shape to spawn.
- `visible`: `bool` — Whether the shape is visible.
- `collidable`: `bool` — Whether the shape is collidable.

**Returns:** `bool` — True if the shape was spawned successfully, False otherwise.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.adapters.multi_sim.MujocoKinematicStructureEntitySpawner._spawn_shape`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:3730 (BodySpawner._spawn_shapes)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:3756 (RegionSpawner._spawn_shapes)`

### Class `BodySpawner`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L3718-L3740`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L3718-L3740) | **Bases:** `KinematicStructureEntitySpawner`, `ABC` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

A spawner to spawn a Body object in the Multiverse simulator.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `entity_type` | `ClassVar[type[Body]]` | `Body` | The type of the entity to spawn. |

#### `BodySpawner._spawn_shapes`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L3728-L3740`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L3728-L3740) (13 LOC)

```python
def _spawn_shapes(self, simulator: BaseSimulator, parent: Body) -> bool
```

**Explanation (Inherited from `semantic_digital_twin.adapters.multi_sim.KinematicStructureEntitySpawner._spawn_shapes`):** Spawns the shapes of a KinematicStructureEntity object in the Multiverse simulator.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `simulator`: `BaseSimulator` — The Multiverse simulator to spawn the shapes in.
- `parent`: `Body`

**Returns:** `bool` — True if all shapes were spawned successfully, False otherwise.

**Implementation Details:**
- Key calls: `all`, `self._spawn_shape`, `{id(s): s for s in parent.visual.shapes + parent.collision.shapes}.values`, `id`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.multi_sim.KinematicStructureEntitySpawner._spawn_shapes) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.multi_sim.KinematicStructureEntitySpawner._spawn_shapes`

### Class `RegionSpawner`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L3744-L3764`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L3744-L3764) | **Bases:** `KinematicStructureEntitySpawner`, `ABC` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

A spawner to spawn a Region object in the Multiverse simulator.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `entity_type` | `ClassVar[type[Region]]` | `Region` | The type of the entity to spawn. |

#### `RegionSpawner._spawn_shapes`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L3754-L3764`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L3754-L3764) (11 LOC)

```python
def _spawn_shapes(self, simulator: BaseSimulator, parent: Region) -> bool
```

**Explanation (Inherited from `semantic_digital_twin.adapters.multi_sim.KinematicStructureEntitySpawner._spawn_shapes`):** Spawns the shapes of a KinematicStructureEntity object in the Multiverse simulator.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `simulator`: `BaseSimulator` — The Multiverse simulator to spawn the shapes in.
- `parent`: `Region`

**Returns:** `bool` — True if all shapes were spawned successfully, False otherwise.

**Implementation Details:**
- Key calls: `all`, `self._spawn_shape`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.multi_sim.KinematicStructureEntitySpawner._spawn_shapes) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.multi_sim.KinematicStructureEntitySpawner._spawn_shapes`

### Class `ConnectionSpawner`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L3768-L3801`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L3768-L3801) | **Bases:** `EntitySpawner` | **Decorators:** `@dataclass` | **Class references:** 5 prod, 0 test

A spawner to spawn a Connection object in the simulator.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `entity_type` | `ClassVar[type[Connection]]` | `Connection` | The type of the entity to spawn. |

#### `ConnectionSpawner._spawn`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L3778-L3787`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L3778-L3787) (10 LOC)

```python
def _spawn(self, simulator: BaseSimulator, entity: Connection) -> bool
```

**Explanation:** Spawns a Connection object in the simulator, including its dof and its child body.

**Parameters:**
- `simulator`: `BaseSimulator` — The simulator to spawn the Connection in.
- `entity`: `Connection` — The Connection object to spawn.

**Returns:** `bool` — True if the Connection was spawned successfully, False otherwise.

**Implementation Details:**
- Key calls: `self._spawn_connection`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.adapters.multi_sim.EntitySpawner._spawn`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:3625 (EntitySpawner.spawn)`

#### `ConnectionSpawner._spawn_connection`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L3790-L3801`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L3790-L3801) (12 LOC)

```python
@abstractmethod
def _spawn_connection(self, simulator: BaseSimulator, connection: Connection) -> bool
```

**Explanation:** Spawns a Connection object in the simulator.

**Parameters:**
- `simulator`: `BaseSimulator` — The simulator to spawn the Connection in.
- `connection`: `Connection` — The Connection object to spawn.

**Returns:** `bool` — True if the Connection was spawned successfully, False otherwise.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.adapters.multi_sim.MujocoConnectionSpawner._spawn_connection`, `semantic_digital_twin.adapters.multi_sim.MujocoFixedConnectionSpawner._spawn_connection`, `semantic_digital_twin.adapters.multi_sim.MujocoFreejointSpawner._spawn_connection`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:3787 (ConnectionSpawner._spawn)`

### Class `FixedConnectionSpawner`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L3805-L3813`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L3805-L3813) | **Bases:** `ConnectionSpawner`, `ABC` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

A spawner to spawn a FixedConnection object in the simulator.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `entity_type` | `ClassVar[type[Connection]]` | `FixedConnection` | The type of the entity to spawn. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Connection1DOFSpawner`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L3817-L3825`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L3817-L3825) | **Bases:** `ConnectionSpawner`, `ABC` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 0 test

A spawner to spawn an ActiveConnection1DOF object in the simulator.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `entity_type` | `ClassVar[type[Connection]]` | `ActiveConnection1DOF` | The type of the entity to spawn. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ConnectionScrewAxisSpawner`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L3829-L3837`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L3829-L3837) | **Bases:** `ConnectionSpawner`, `ABC` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

A spawner to spawn a ScrewAxisConnection object in the simulator.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `entity_type` | `ClassVar[type[Connection]]` | `ScrewAxisConnection` | The type of the entity to spawn. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Connection6DOFSpawner`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L3841-L3849`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L3841-L3849) | **Bases:** `ConnectionSpawner`, `ABC` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

A spawner to spawn a Connection6DoF object in the simulator.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `entity_type` | `ClassVar[type[Connection]]` | `Connection6DoF` | The type of the entity to spawn. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ActuatorSpawner`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L3853-L3884`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L3853-L3884) | **Bases:** `EntitySpawner` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

A spawner to spawn an Actuator object in the simulator.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `entity_type` | `ClassVar[type[Actuator]]` | `Actuator` | The type of the entity to spawn. |

#### `ActuatorSpawner._spawn`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L3863-L3872`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L3863-L3872) (10 LOC)

```python
def _spawn(self, simulator: BaseSimulator, entity: Actuator) -> bool
```

**Explanation:** Spawns an Actuator object in the simulator, including its dof.

**Parameters:**
- `simulator`: `BaseSimulator` — The simulator to spawn the entity in.
- `entity`: `Actuator` — The Actuator object to spawn.

**Returns:** `bool` — True if the entity is spawned successfully, False otherwise.

**Implementation Details:**
- Key calls: `self._spawn_actuator`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.adapters.multi_sim.EntitySpawner._spawn`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:3625 (EntitySpawner.spawn)`

#### `ActuatorSpawner._spawn_actuator`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L3875-L3884`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L3875-L3884) (10 LOC)

```python
@abstractmethod
def _spawn_actuator(self, simulator: BaseSimulator, actuator: Actuator) -> bool
```

**Explanation:** Spawns an Actuator object in the simulator.

**Parameters:**
- `simulator`: `BaseSimulator` — The simulator to spawn the entity in.
- `actuator`: `Actuator` — The Actuator object to spawn.

**Returns:** `bool` — True if the Actuator was spawned successfully, False otherwise.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.adapters.multi_sim.MujocoActuatorSpawner._spawn_actuator`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:3872 (ActuatorSpawner._spawn)`

### Class `MujocoEntitySpawner`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L3888-L3921`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L3888-L3921) | **Bases:** `EntitySpawner`, `ABC` | **Decorators:** `@dataclass` | **Class references:** 6 prod, 0 test

A spawner to spawn a WorldEntity object in the Mujoco simulator.

#### `MujocoEntitySpawner._add_to_simulator`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L3893-L3921`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L3893-L3921) (29 LOC)

```python
def _add_to_simulator(self, simulator: MujocoSimulator, entity: KinematicStructureEntity | Connection | Actuator, element_type: MujocoElementType, properties: dict[str, Any], parent: KinematicStructureEntity | None=None) -> bool
```

**Explanation:** Calls `simulator.add_entity` with the mapped simulator model name (`self.element_names.of(entity)`), `element_type`, `properties`, and optional mapped `parent_name`, returning `True` only when the simulator callback reports `SUCCESS_AFTER_EXECUTION_ON_MODEL`.

**Contract (Docstring):** Add an entity to the simulator's model under the name the model knows it by.

**Parameters:**
- `simulator`: `MujocoSimulator` — The simulator to add the entity to.
- `entity`: `KinematicStructureEntity | Connection | Actuator` — The entity to add.
- `element_type`: `MujocoElementType` — The kind of element the entity is added as.
- `properties`: `dict[str, Any]` — The properties of the element, apart from its name.
- `parent`: `KinematicStructureEntity | None` = `None` — The entity whose body the element is added to, if it is added to one.

**Returns:** `bool` — Whether the simulator added the element.

**Implementation Details:**
- Key calls: `simulator.add_entity`, `self.element_names.of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:3939 (MujocoKinematicStructureEntitySpawner._spawn_kinematic_structure_entity)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4002 (MujocoConnectionSpawner._spawn_connection)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4046 (MujocoFreejointSpawner._spawn_connection)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4092 (MujocoActuatorSpawner._spawn_actuator)`

### Class `MujocoKinematicStructureEntitySpawner`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L3925-L3968`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L3925-L3968) | **Bases:** `MujocoEntitySpawner`, `KinematicStructureEntitySpawner`, `ABC` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

A spawner to spawn a KinematicStructureEntity object in the Mujoco simulator.

#### `MujocoKinematicStructureEntitySpawner._spawn_kinematic_structure_entity`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L3932-L3945`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L3932-L3945) (14 LOC)

```python
def _spawn_kinematic_structure_entity(self, simulator: MujocoSimulator, entity: KinematicStructureEntity) -> bool
```

**Explanation (Inherited from `semantic_digital_twin.adapters.multi_sim.KinematicStructureEntitySpawner._spawn_kinematic_structure_entity`):** Spawns a KinematicStructureEntity object in the Multiverse simulator.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `simulator`: `MujocoSimulator` — The Multiverse simulator to spawn the entity in.
- `entity`: `KinematicStructureEntity` — The KinematicStructureEntity object to spawn.

**Returns:** `bool` — True if the entity was spawned successfully, False otherwise.

**Implementation Details:**
- Key calls: `self._add_to_simulator`, `MujocoKinematicStructureEntityConverter.convert`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.multi_sim.KinematicStructureEntitySpawner._spawn_kinematic_structure_entity) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.multi_sim.KinematicStructureEntitySpawner._spawn_kinematic_structure_entity`

#### `MujocoKinematicStructureEntitySpawner._spawn_shape`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L3947-L3968`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L3947-L3968) (22 LOC)

```python
def _spawn_shape(self, parent: Body, simulator: MujocoSimulator, shape: Shape, visible: bool, collidable: bool) -> bool
```

**Explanation (Inherited from `semantic_digital_twin.adapters.multi_sim.KinematicStructureEntitySpawner._spawn_shape`):** Spawns a shape in the Multiverse simulator and attaches it to its parent body or region.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `parent`: `Body` — The parent body or region to attach the shape to.
- `simulator`: `MujocoSimulator` — The Multiverse simulator to spawn the shape in.
- `shape`: `Shape` — The shape to spawn.
- `visible`: `bool` — Whether the shape is visible.
- `collidable`: `bool` — Whether the shape is collidable.

**Returns:** `bool` — True if the shape was spawned successfully, False otherwise.

**Implementation Details:**
- Key calls: `simulator.add_entity`, `self.element_names.of`, `shape_props.pop`, `MujocoGeomConverter.convert`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.multi_sim.KinematicStructureEntitySpawner._spawn_shape) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.multi_sim.KinematicStructureEntitySpawner._spawn_shape`

### Class `MujocoBodySpawner`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L3972-L3977`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L3972-L3977) | **Bases:** `MujocoKinematicStructureEntitySpawner`, `BodySpawner` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 0 test

A spawner to spawn a Body object in the Mujoco simulator.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MujocoRegionSpawner`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L3981-L3986`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L3981-L3986) | **Bases:** `MujocoKinematicStructureEntitySpawner`, `RegionSpawner` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 0 test

A spawner to spawn a Region object in the Mujoco simulator.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MujocoConnectionSpawner`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L3990-L4008`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L3990-L4008) | **Bases:** `MujocoEntitySpawner`, `ConnectionSpawner` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

A spawner to spawn a Connection object in the Mujoco simulator.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `mujoco_joint_converter` | `ClassVar[type[MujocoJointConverter]]` | `Any` |  |

#### `MujocoConnectionSpawner._spawn_connection`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L3997-L4008`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L3997-L4008) (12 LOC)

```python
def _spawn_connection(self, simulator: MujocoSimulator, connection: Connection) -> bool
```

**Explanation (Inherited from `semantic_digital_twin.adapters.multi_sim.ConnectionSpawner._spawn_connection`):** Spawns a Connection object in the simulator.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `simulator`: `MujocoSimulator` — The simulator to spawn the Connection in.
- `connection`: `Connection` — The Connection object to spawn.

**Returns:** `bool` — True if the Connection was spawned successfully, False otherwise.

**Implementation Details:**
- Key calls: `self._add_to_simulator`, `Mujoco1DOFJointConverter.convert`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.multi_sim.ConnectionSpawner._spawn_connection) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.multi_sim.ConnectionSpawner._spawn_connection`

### Class `MujocoFixedConnectionSpawner`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L4012-L4020`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L4012-L4020) | **Bases:** `MujocoEntitySpawner`, `FixedConnectionSpawner` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 0 test

This spawner does nothing. FixedConnections are implicitly created in Mujoco.

#### `MujocoFixedConnectionSpawner._spawn_connection`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L4017-L4020`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L4017-L4020) (4 LOC)

```python
def _spawn_connection(self, simulator: MujocoSimulator, connection: Connection) -> bool
```

**Explanation (Inherited from `semantic_digital_twin.adapters.multi_sim.ConnectionSpawner._spawn_connection`):** Spawns a Connection object in the simulator.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `simulator`: `MujocoSimulator` — The simulator to spawn the Connection in.
- `connection`: `Connection` — The Connection object to spawn.

**Returns:** `bool` — True if the Connection was spawned successfully, False otherwise.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.multi_sim.ConnectionSpawner._spawn_connection) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.multi_sim.ConnectionSpawner._spawn_connection`

### Class `MujocoScrewAxisJointSpawner`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L4024-L4034`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L4024-L4034) | **Bases:** `MujocoConnectionSpawner`, `ConnectionScrewAxisSpawner` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 0 test

A spawner to spawn a ScrewAxisConnection object in the MuJoCo simulator.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `mujoco_joint_converter` | `ClassVar[type[MujocoJointConverter]]` | `MujocoScrewAxisJointConverter` | The converter that turns the connection into a MuJoCo joint. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MujocoFreejointSpawner`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L4038-L4052`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L4038-L4052) | **Bases:** `MujocoEntitySpawner`, `Connection6DOFSpawner` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 0 test

A spawner to spawn a Connection6DoF object in the MuJoCo simulator.

#### `MujocoFreejointSpawner._spawn_connection`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L4043-L4052`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L4043-L4052) (10 LOC)

```python
def _spawn_connection(self, simulator: MujocoSimulator, connection: Connection) -> bool
```

**Explanation (Inherited from `semantic_digital_twin.adapters.multi_sim.ConnectionSpawner._spawn_connection`):** Spawns a Connection object in the simulator.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `simulator`: `MujocoSimulator` — The simulator to spawn the Connection in.
- `connection`: `Connection` — The Connection object to spawn.

**Returns:** `bool` — True if the Connection was spawned successfully, False otherwise.

**Implementation Details:**
- Key calls: `self._add_to_simulator`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.multi_sim.ConnectionSpawner._spawn_connection) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.multi_sim.ConnectionSpawner._spawn_connection`

### Class `MujocoActuatorSpawner`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L4056-L4094`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L4056-L4094) | **Bases:** `MujocoEntitySpawner`, `ActuatorSpawner` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 0 test

A spawner to spawn a MujocoActuator object in the MuJoCo simulator.

#### `MujocoActuatorSpawner._spawn_actuator`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L4061-L4094`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L4061-L4094) (34 LOC)

```python
def _spawn_actuator(self, simulator: MujocoSimulator, actuator: Actuator) -> bool
```

**Explanation:** Dynamically spawns a new `Actuator` into a running `MujocoSimulator` by converting its properties with `MujocoActuatorConverter`, locating the `World` connection owning its single `DegreeOfFreedom`, resolving the MuJoCo joint spec (raising `MujocoEntityNotFoundError` if missing), binding `mjTRN_JOINT` transmission, and delegating insertion to `_add_to_simulator`.

**Inherited Contract (`semantic_digital_twin.adapters.multi_sim.ActuatorSpawner._spawn_actuator`):** Spawns an Actuator object in the simulator.

**Parameters:**
- `simulator`: `MujocoSimulator` — The simulator to spawn the entity in.
- `actuator`: `Actuator` — The Actuator object to spawn.

**Returns:** `bool` — True if the Actuator was spawned successfully, False otherwise.

**Implementation Details:**
- Key calls: `self._add_to_simulator`, `MujocoEntityNotFoundError`, `simulator.get_joint`, `MujocoConnectionJoints.of(connection, actuator._world, self.element_names).joint_name_of`, `MujocoConnectionJoints.of`, `next`, `MujocoActuatorConverter.convert`
- Raises: `MujocoEntityNotFoundError`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.multi_sim.ActuatorSpawner._spawn_actuator) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.multi_sim.ActuatorSpawner._spawn_actuator`

### Class `_MultiSimStateCallback`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L4098-L4108`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L4098-L4108) | **Bases:** `StateChangeCallback` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 2 prod, 0 test

Sibling callback owned by a `MultiSimSynchronizer`. Forwards
world-state-change notifications to the synchronizer so it can push the
new world state into its simulator.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `synchronizer` | `MultiSimSynchronizer` | `field(kw_only=True)` |  |

#### `_MultiSimStateCallback.on_state_change`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L4107-L4108`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L4107-L4108) (2 LOC)

```python
def on_state_change(self, **kwargs)
```

**Explanation:** World state-change callback hook that forwards state notifications from `World` to `self.synchronizer._on_state_change()` so updated DoF values are pushed into the running simulator.

**Parameters:**
- `**kwargs`

**Implementation Details:**
- Key calls: `self.synchronizer._on_state_change`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.callbacks.callback.StateChangeCallback.on_state_change) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.callbacks.callback.StateChangeCallback.on_state_change`

### Class `MultiSimSynchronizer`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L4112-L4197`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L4112-L4197) | **Bases:** `ModelChangeCallback`, `ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 5 prod, 0 test

A callback to synchronize the world model with the simulator.

Listens to world *model* changes (entity/connection/actuator additions)
via the `ModelChangeCallback` base and spawns the matching entities
in the simulator. In addition, a sibling `_MultiSimStateCallback`
is created in `__post_init__` that listens to world *state* changes and
routes them to `_on_state_change` so concrete synchronizers can
push the new state into the simulator (the *world → sim* direction).

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `simulator` | `BaseSimulator` | `field(kw_only=True)` | The simulator to synchronize with the world. |
| `entity_converter` | `type[EntityConverter]` | `NoneType` | The converter to convert WorldEntity, Shape, and Connection objects to dictionaries of properties for the simulator. |
| `entity_spawner` | `type[EntitySpawner]` | `NoneType` | The spawner to spawn WorldEntity, Shape, and Connection objects in the simulator. |
| `element_names` | `SimulatorModelNames` | `field(kw_only=True)` | The name every entity of the world is built into the simulator's model under. |
| `_state_callback` | `_MultiSimStateCallback \| None` | `field(init=False, default=None, repr=False)` | Sibling state-change callback registered in `world.state.state_change_callbacks`. |

#### `MultiSimSynchronizer.__post_init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L4151-L4156`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L4151-L4156) (6 LOC)

```python
def __post_init__(self)
```

**Explanation:** Initializes the base model-change callback via `super().__post_init__()` and registers a companion `_MultiSimStateCallback` on `self._world` so both structural model edits and continuous state updates are synchronized with the simulator.

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self._state_callback`
- Key calls: `_MultiSimStateCallback`, `super().__post_init__`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.callbacks.callback.ModelChangeCallback.__post_init__`, `semantic_digital_twin.world_description.world_entity.WorldEntity.__post_init__`
- Overridden by: `semantic_digital_twin.adapters.multi_sim.MujocoSynchronizer.__post_init__`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4289 (MujocoSynchronizer.__post_init__)`

#### `MultiSimSynchronizer.on_model_change`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L4158-L4180`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L4158-L4180) (23 LOC)

```python
def on_model_change(self, **kwargs)
```

**Explanation:** Reacts to the latest `World` model modification block by dynamically spawning newly added `KinematicStructureEntity`, `Connection`, and `Actuator` objects into `self.simulator` through `self.entity_spawner.spawn` using `self.element_names`.

**Parameters:**
- `**kwargs`

**Implementation Details:**
- Key calls: `isinstance`, `self.entity_spawner.spawn`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.callbacks.callback.ModelChangeCallback.on_model_change) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.callbacks.callback.ModelChangeCallback.on_model_change`

#### `MultiSimSynchronizer.stop`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L4182-L4186`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L4182-L4186) (5 LOC)

```python
def stop(self)
```

**Explanation (Inherited from `semantic_digital_twin.callbacks.callback.Callback.stop`):** Stop the callback.

Should be overridden by the Subclasses. Subclasses should call super().stop()
after their own cleanup.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self._state_callback`
- Key calls: `super().stop`, `super`, `self._state_callback.stop`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.callbacks.callback.ModelChangeCallback.stop`, `semantic_digital_twin.callbacks.callback.Callback.stop`
- Overridden by: `semantic_digital_twin.adapters.multi_sim.MujocoSynchronizer.stop`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4848 (MujocoSynchronizer.stop)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4954 (MultiSim.stop_simulation)`

#### `MultiSimSynchronizer._on_state_change`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L4189-L4197`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L4189-L4197) (9 LOC)

```python
@abstractmethod
def _on_state_change(self) -> None
```

**Explanation:** Push the current `world.state` into the backing simulator.

Called from the thread that mutated `world.state` (typically the
user thread). Concrete subclasses implement the simulator-specific
write path.

**Returns:** `None`

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.adapters.multi_sim.MujocoSynchronizer._on_state_change`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4108 (_MultiSimStateCallback.on_state_change)`

### Class `JointBackedConnection`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L4201-L4218`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L4201-L4218) | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

A connection paired with the MuJoCo joint that backs it.

Resolving a connection to its joint costs a name lookup, so the two sync
directions carry the resolved address alongside the connection rather than
each looking it up again.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `connection` | `Connection` | *(required)* | The connection in the world. |
| `qpos_address` | `int` | *(required)* | Index at which this joint's values start in `_mj_data.qpos`. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MujocoServoCommands`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L4222-L4235`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L4222-L4235) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 0 test

What a `MujocoSynchronizer` has commanded its actuators to at one moment.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `position_set_points` | `dict[UUID, float]` | *(required)* | The position each position servo is commanded to, by the id of its degree of freedom. |
| `sent_controls` | `dict[str, float]` | *(required)* | The control input last handed to each actuator, by the actuator's name. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MujocoSynchronizer`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L4239-L4848`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L4239-L4848) | **Bases:** `MultiSimSynchronizer` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 5 prod, 2 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `simulator` | `MujocoSimulator` | *(required)* |  |
| `entity_converter` | `type[EntityConverter]` | `field(default=MujocoConverter)` |  |
| `entity_spawner` | `type[EntitySpawner]` | `field(default=MujocoEntitySpawner)` |  |
| `UNTHROTTLED_SYNC_RATE_HZ` | `ClassVar[float]` | `float('inf')` | Assign this to `sync_rate_hz` to sync on every single call, i.e. to not throttle the *sim → world* direction at all: since `1 / sync_rate_hz` is then exactly `0.0`, the "less than 1 / sync_rate_hz seconds elapsed" skip condition in `_sim_to_world` can never trigger. Distinct from `sync_rate_hz <= 0`, which disables that direction entirely. |
| `sync_rate_hz` | `float` | `30` | Throttle (in wall-clock Hz) for the *sim → world* direction: how often `_sim_to_world` is allowed to pull `_mj_data.qpos` back into `world.state` from the physics thread. `_sim_to_world` is invoked after every `mj_step`, but a call is skipped if less than `1 / sync_rate_hz` seconds have elapsed since the last successful sync.  Set `<= 0` to **disable the sim → world direction entirely**: no qpos values are pulled back, so `world.state` will not reflect joint motion produced by the simulator (gravity, contacts, actuator dynamics, etc.). The opposite *world → sim* direction (driven by `_on_state_change`) is independent of this setting and continues to push `world.state` changes into MuJoCo regardless. Set to `UNTHROTTLED_SYNC_RATE_HZ` for the opposite extreme: sync on every call, with no throttling at all. |
| `_last_sync_time` | `float` | `field(init=False, default=0.0, repr=False)` |  |
| `_sent_controls` | `dict[str, float]` | `field(init=False, default_factory=dict, repr=False)` | The control input last handed to each actuator, by the actuator's name, so that only a changed one is handed over again. |
| `_position_set_points` | `dict[UUID, float]` | `field(init=False, default_factory=dict, repr=False)` | The position each position servo is commanded to, by the id of its degree of freedom. The world holds the position the physics measures instead, so the two drift apart while an obstacle holds the joint back. |

#### `MujocoSynchronizer.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L4288-L4290`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L4288-L4290) (3 LOC)

```python
def __post_init__(self)
```

**Explanation:** Completes `MultiSimSynchronizer` initialization and installs `self._sim_to_world` as `self.simulator.read_data_from_simulator` so the physics thread pulls MuJoCo state back into `World` after simulation steps.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().__post_init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.multi_sim.MultiSimSynchronizer.__post_init__, semantic_digital_twin.callbacks.callback.ModelChangeCallback.__post_init__, semantic_digital_twin.world_description.world_entity.WorldEntity.__post_init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.multi_sim.MultiSimSynchronizer.__post_init__`, `semantic_digital_twin.callbacks.callback.ModelChangeCallback.__post_init__`, `semantic_digital_twin.world_description.world_entity.WorldEntity.__post_init__`

#### `MujocoSynchronizer._resolve_qpos_address`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L4292-L4305`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L4292-L4305) (14 LOC)

```python
def _resolve_qpos_address(self, connection: Connection) -> int | None
```

**Explanation:** Resolve the qpos address for the MuJoCo joint backing `connection`,
or `None` if the joint is not present in the model.

**Parameters:**
- `connection`: `Connection`

**Returns:** `int | None`

**Implementation Details:**
- Key calls: `mujoco.mj_name2id`, `self.element_names.of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4343 (MujocoSynchronizer._joint_backed_connections)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_multi_sim.py:1680 (test_pose_written_during_sim_to_world_pull_reaches_the_simulator)`, `test/semantic_digital_twin_test/test_adapters/test_multi_sim.py:1762 (test_pose_write_waits_for_the_running_physics_step)`

#### `MujocoSynchronizer._make_pose_matrix`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L4308-L4318`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L4308-L4318) (11 LOC)

```python
@staticmethod
def _make_pose_matrix(xyz: numpy.ndarray, rotation_matrix: numpy.ndarray) -> numpy.ndarray
```

**Explanation:** Build a 4×4 homogeneous pose matrix from a translation and a 3×3
rotation matrix.

**Parameters:**
- `xyz`: `numpy.ndarray`
- `rotation_matrix`: `numpy.ndarray`

**Returns:** `numpy.ndarray` — Returns `pose`.

**Implementation Details:**
- Key calls: `numpy.eye`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4667 (MujocoSynchronizer._read_6dof_from_qpos)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4777 (MujocoSynchronizer._write_6dof_to_qpos)`

#### `MujocoSynchronizer._decompose_pose_matrix`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L4321-L4329`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L4321-L4329) (9 LOC)

```python
@staticmethod
def _decompose_pose_matrix(pose: numpy.ndarray) -> tuple[numpy.ndarray, numpy.ndarray]
```

**Explanation:** Decompose a 4×4 homogeneous pose matrix into `(xyz, quat_xyzw)`.

**Parameters:**
- `pose`: `numpy.ndarray`

**Returns:** `tuple[numpy.ndarray, numpy.ndarray]` — Returns `(xyz, quat_xyzw)`.

**Implementation Details:**
- Key calls: `Rotation.from_matrix(pose[:3, :3]).as_quat`, `Rotation.from_matrix`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4676 (MujocoSynchronizer._read_6dof_from_qpos)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4784 (MujocoSynchronizer._write_6dof_to_qpos)`

#### `MujocoSynchronizer._joint_backed_connections`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L4331-L4348`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L4331-L4348) (18 LOC)

```python
def _joint_backed_connections(self) -> Iterator[JointBackedConnection]
```

**Explanation:** Yield every connection that a MuJoCo joint can be synced with, paired
with the qpos address of that joint.

Fixed connections carry no DoFs, and a connection that does not resolve
to a joint is not in the compiled model, so neither has anything to
sync. Both sync directions walk the same set, so they share this.

**Returns:** `Iterator[JointBackedConnection]`

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `isinstance`, `self._resolve_qpos_address`, `JointBackedConnection`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4379 (MujocoSynchronizer._read_connections_from_qpos)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4404 (MujocoSynchronizer._mimic_qpos_addresses)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4469 (MujocoSynchronizer._write_connections_to_qpos)`

#### `MujocoSynchronizer._warn_unsupported_connection`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L4351-L4363`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L4351-L4363) (13 LOC)

```python
@staticmethod
def _warn_unsupported_connection(direction: str, connection: Connection) -> None
```

**Explanation:** Report a connection that has a MuJoCo joint but no sync implementation.

**Parameters:**
- `direction`: `str` — Which way the sync was going, for the message.
- `connection`: `Connection` — The connection that could not be synced.

**Returns:** `None`

**Implementation Details:**
- Key calls: `logger.warning`, `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4391 (MujocoSynchronizer._read_connections_from_qpos)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4493 (MujocoSynchronizer._write_connections_to_qpos)`

#### `MujocoSynchronizer._read_connections_from_qpos`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L4365-L4393`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L4365-L4393) (29 LOC)

```python
def _read_connections_from_qpos(self) -> bool
```

**Explanation:** Acquires `self.simulator._model_lock` to read a coherent snapshot of `_mj_data.qpos` into `world.state` for every joint-backed connection. It reads `Connection6DoF` via `_read_6dof_from_qpos`, reads non-mimic `ActiveConnection1DOF` joints via `_read_1dof_from_qpos` (skipping addresses in `_mimic_qpos_addresses()`), reads measured actuator positions, and returns whether any state changed.

**Contract (Docstring):** Copy `_mj_data.qpos` into `world.state` for every joint-backed
connection.

Held under `_model_lock` so the whole pull sees one coherent
post-step state rather than a mixture of poses from either side of an
`mj_step` running on the physics thread.

**Returns:** `bool` — Whether any connection was read.

**Implementation Details:**
- Key calls: `self._mimic_qpos_addresses`, `self._joint_backed_connections`, `self._read_6dof_from_qpos`, `self._read_1dof_from_qpos`, `self._warn_unsupported_connection`, `self._read_measured_positions`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4731 (MujocoSynchronizer._sim_to_world)`

#### `MujocoSynchronizer._mimic_qpos_addresses`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L4395-L4424`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L4395-L4424) (30 LOC)

```python
def _mimic_qpos_addresses(self) -> set[int]
```

**Explanation:** Inspects `mjEQ_JOINT` equality constraints on `self.simulator._mj_model` and returns the set of `qpos` addresses for follower joints coupled to another joint sharing the same `raw_dof.id`. Excluding these addresses prevents mimic joints from overwriting the primary joint's measured DoF position during sim-to-world sync.

**Returns:** `set[int]` — The qpos address of every joint that a MuJoCo equality couples to another joint of the same degree of freedom. Such a joint only follows the other one, which measures the degree of freedom's position.

**Implementation Details:**
- Key calls: `range`, `degree_of_freedom_id_by_qpos_address.get`, `mimic_qpos_addresses.add`, `int`, `set`, `self._joint_backed_connections`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4378 (MujocoSynchronizer._read_connections_from_qpos)`

#### `MujocoSynchronizer._read_measured_positions`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L4426-L4442`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L4426-L4442) (17 LOC)

```python
def _read_measured_positions(self) -> bool
```

**Explanation:** Copy into `world.state` the positions the simulation measures beyond those of
the joints named after their connections, such as a drive's odometry.

**Returns:** `bool` — Whether any position was read.

**Implementation Details:**
- Key calls: `MujocoConnectionJoints.of(connection, self._world, self.element_names).measured_positions`, `MujocoConnectionJoints.of`, `measured_positions.items`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4392 (MujocoSynchronizer._read_connections_from_qpos)`

#### `MujocoSynchronizer._write_connections_to_qpos`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L4444-L4495`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L4444-L4495) (52 LOC)

```python
def _write_connections_to_qpos(self, positions: NDArray[numpy.float64], previous_positions: NDArray[numpy.float64]) -> None
```

**Explanation:** Acquires `self.simulator._model_lock` (inside `World._world_lock`) to push changed `World` DoF positions into `_mj_data.qpos` without losing writes to concurrent RK4 integration steps. It pushes `Connection6DoF` poses and unactuated `ActiveConnection1DOF` positions, while updating position setpoints and issuing actuator commands via `_move_position_set_points` and `_command_actuators` for actuated joints.

**Contract (Docstring):** Push `world.state` into `_mj_data.qpos` for every joint-backed
connection whose DoF values differ from `previous_positions`.

`_model_lock` is what serialises access to `_mj_data` against the
physics thread, and holding it here is not just about torn reads: the
model integrates with RK4, and `mj_step` writes the integrated qpos
back from state it saved at the top of the step, so a write that lands
mid-step is overwritten and vanishes. The body then simply carries on
from its old pose, with nothing raised anywhere. Acquired inside
`_world_lock` to match the order `modify_world` already
establishes.

**Parameters:**
- `positions`: `NDArray[numpy.float64]` — The current `world.state` positions.
- `previous_positions`: `NDArray[numpy.float64]` — The positions as of the last notification, used to find what changed. Must be the same length as `positions`.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._joint_backed_connections`, `self._write_6dof_to_qpos`, `self._write_1dof_to_qpos`, `self._warn_unsupported_connection`, `self._move_position_set_points`, `self._command_actuators`, `self._actuator_names_by_degree_of_freedom`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4842 (MujocoSynchronizer._on_state_change)`

#### `MujocoSynchronizer._move_position_set_points`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L4497-L4520`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L4497-L4520) (24 LOC)

```python
def _move_position_set_points(self, positions: NDArray[numpy.float64], previous_positions: NDArray[numpy.float64]) -> None
```

**Explanation:** Move the set point of every position servo by as much as the world's position of
its degree of freedom was commanded to move since the last notification.

**Parameters:**
- `positions`: `NDArray[numpy.float64]` — The current `world.state` positions.
- `previous_positions`: `NDArray[numpy.float64]` — The positions as of the last notification.

**Returns:** `None`

**Implementation Details:**
- Key calls: `isinstance`, `self._position_set_points.get`, `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4494 (MujocoSynchronizer._write_connections_to_qpos)`

#### `MujocoSynchronizer._actuator_names_by_degree_of_freedom`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L4522-L4531`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L4522-L4531) (10 LOC)

```python
def _actuator_names_by_degree_of_freedom(self) -> dict[Any, str]
```

**Explanation:** Implementation defined in source.

**Returns:** `dict[Any, str]` — The name of the actuator driving each actuated degree of freedom, by the degree of freedom's id.

**Implementation Details:**
- Key calls: `self.element_names.of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4467 (MujocoSynchronizer._write_connections_to_qpos)`

#### `MujocoSynchronizer._actuator_controls`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L4533-L4567`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L4533-L4567) (35 LOC)

```python
def _actuator_controls(self) -> dict[str, float]
```

**Explanation:** Computes the dictionary of MuJoCo actuator control values keyed by simulator actuator name. `PositionServo` actuators are evaluated via `_position_servo_control`, other actuators are mapped through `MujocoConnectionJoints.of(...).control_of(actuator)` (or raw `set_point` for tendons), and any connection-owned internal actuators are merged via `own_actuator_controls()`.

**Returns:** `dict[str, float]` — The control input of every actuator, by its name, as the realisation of the connection moving its degree of freedom works it out from the actuator's set point, and of every actuator a realisation builds itself. A position servo is controlled by `_position_servo_control`.

**Implementation Details:**
- Key calls: `controls.update`, `MujocoConnectionJoints.of(connection, self._world, self.element_names).own_actuator_controls`, `MujocoConnectionJoints.of`, `isinstance`, `self.element_names.of`, `self._position_servo_control`, `connection_by_dof_id.get`, `MujocoConnectionJoints.of(connection, self._world, self.element_names).control_of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4594 (MujocoSynchronizer._command_actuators)`

#### `MujocoSynchronizer._position_servo_control`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L4569-L4584`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L4569-L4584) (16 LOC)

```python
def _position_servo_control(self, servo: PositionServo) -> float
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `servo`: `PositionServo` — A position servo of the world.

**Returns:** `float` — The control input that makes `servo` push its joint towards its entry in `_position_set_points` and, by the damping of its gains, towards the velocity the world commands, so the joint follows a moving set point without trailing behind it.

**Implementation Details:**
- Key calls: `float`, `self._position_set_points.setdefault`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4550 (MujocoSynchronizer._actuator_controls)`

#### `MujocoSynchronizer._command_actuators`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L4586-L4600`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L4586-L4600) (15 LOC)

```python
def _command_actuators(self) -> None
```

**Explanation:** Hand every actuator whose control input changed its new one, instead of writing
the world's positions into `qpos`: a position servo's joint then reaches its
set point through the actuator's own dynamics, as fast and as hard as its gains
allow, rather than being teleported there, and a velocity servo's joint moves
at its set point.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._actuator_controls().items`, `self._actuator_controls`, `self._sent_controls.get`, `self.simulator.set_actuator_control`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4495 (MujocoSynchronizer._write_connections_to_qpos)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4613 (MujocoSynchronizer.command_actuators_from_world_state)`

#### `MujocoSynchronizer.command_actuators_from_world_state`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L4602-L4613`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L4602-L4613) (12 LOC)

```python
def command_actuators_from_world_state(self) -> None
```

**Explanation:** Hand every actuator the control input the world currently commands it to.

A freshly reset simulation leaves every control input at zero, which would
send a position servo's joint rushing towards the origin the moment the
physics starts. Every position servo's set point restarts at the position the
world holds for its joint.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._command_actuators`, `self._position_set_points.clear`, `self._sent_controls.clear`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:5030 (MujocoSim.start_stepped_simulation)`

#### `MujocoSynchronizer.servo_commands`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L4616-L4623`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L4616-L4623) (8 LOC)

```python
@property
def servo_commands(self) -> MujocoServoCommands
```

**Explanation:** A copy of what the actuators are commanded to now.

**Returns:** `MujocoServoCommands` — Returns `MujocoServoCommands(position_set_points=dict(self._position_set_points), sent_controls=dict(self._sent_controls))`.

**Implementation Details:**
- Key calls: `MujocoServoCommands`, `dict`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:5064 (MujocoSim.take_snapshot)`

#### `MujocoSynchronizer.restore_world_state`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L4625-L4649`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L4625-L4649) (25 LOC)

```python
def restore_world_state(self, *, world_state: NDArray[numpy.float64], servo_commands: MujocoServoCommands) -> None
```

**Explanation:** Restores `self._world.state` across all `Derivatives` rows and reinstates `_position_set_points` and `_sent_controls` from `servo_commands` without echoing changes back into the simulator. It pauses `_state_callback` under `World._world_lock`, notifies state change, rebases `previous_world_state`, and always resumes the callback in a `finally` block.

**Contract (Docstring):** Put the world back to an earlier state and the actuators back to what they were
commanded to then, without pushing that state into the simulator.

**Parameters:**
- `world_state`: `NDArray[numpy.float64]` — The world's state, one row per member of `Derivatives`, one column per degree of freedom.
- `servo_commands`: `MujocoServoCommands` — What the actuators were commanded to at that state.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._position_set_points`, `self._sent_controls`
- Key calls: `self._state_callback.pause`, `self._world.state.set_derivative`, `self._world.notify_state_change`, `self._state_callback.update_previous_world_state`, `self._state_callback.resume`, `dict`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:5083 (MujocoSim.restore_snapshot)`

#### `MujocoSynchronizer._read_6dof_from_qpos`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L4651-L4684`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L4651-L4684) (34 LOC)

```python
def _read_6dof_from_qpos(self, connection: Connection6DoF, qpos_address: int) -> None
```

**Explanation:** Reads a 7-element free-joint block (`xyz`, scalar-first `qwxyz`) from `_mj_data.qpos[qpos_address:qpos_address+7]`, removes `connection.parent_T_connection_expression` via matrix inversion to recover `conn_T_child`, and writes the decomposed translation and quaternion into `world.state` for `connection`'s seven DoFs.

**Contract (Docstring):** Copy a 6DoF MuJoCo free-joint qpos block into `world.state` for
`connection`.

**Parameters:**
- `connection`: `Connection6DoF` — The 6DoF connection whose DoFs are written.
- `qpos_address`: `int` — Index of the free joint's 7-value qpos block.

**Returns:** `None`

**Implementation Details:**
- Key calls: `float`, `self._decompose_pose_matrix`, `HomogeneousTransformationMatrix.invert_numeric_matrix`, `connection.parent_T_connection_expression.to_np`, `self._make_pose_matrix`, `Rotation.from_quat(qwxyz.tolist(), scalar_first=True).as_matrix`, `Rotation.from_quat`, `qwxyz.tolist`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4383 (MujocoSynchronizer._read_connections_from_qpos)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_multi_sim.py:1636 (test_pose_written_during_sim_to_world_pull_reaches_the_simulator)`, `test/semantic_digital_twin_test/test_adapters/test_multi_sim.py:1691 (test_pose_written_during_sim_to_world_pull_reaches_the_simulator)`, `test/semantic_digital_twin_test/test_adapters/test_multi_sim.py:1659 (test_pose_written_during_sim_to_world_pull_reaches_the_simulator)`

#### `MujocoSynchronizer._read_1dof_from_qpos`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L4686-L4697`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L4686-L4697) (12 LOC)

```python
def _read_1dof_from_qpos(self, connection: ActiveConnection1DOF, qpos_address: int) -> None
```

**Explanation:** Copy a single MuJoCo qpos slot into `world.state` for `connection`.

**Parameters:**
- `connection`: `ActiveConnection1DOF` — The 1DoF connection whose DoF is written.
- `qpos_address`: `int` — Index of the joint's single qpos slot.

**Returns:** `None`

**Implementation Details:**
- Key calls: `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4388 (MujocoSynchronizer._read_connections_from_qpos)`

#### `MujocoSynchronizer._sim_to_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L4699-L4738`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L4699-L4738) (40 LOC)

```python
def _sim_to_world(self) -> None
```

**Explanation:** Physics-thread callback invoked after `mj_step` to synchronize MuJoCo `qpos` back into `world.state`, throttled to `self.sync_rate_hz` wall-clock Hz. Under `World._world_lock`, it pauses `_state_callback` so `notify_state_change()` does not echo back to the simulator, pulls joint positions via `_read_connections_from_qpos()`, updates the diff baseline, and resumes the callback in `finally`.

**Contract (Docstring):** Copy `_mj_data.qpos` back into `world.state`.

Called by `physics_simulators.base_simulator.BaseSimulator.step`
on the physics thread after every `mj_step`. Throttled to
`sync_rate_hz` wall-clock Hz. The sibling state-change callback is
paused across the write so our own `notify_state_change` does not
echo back into `_on_state_change`.

The whole pull runs under `World._world_lock`. `WorldState` takes
that lock per accessor, so holding it only for the individual writes
would let a writer thread land in the middle of this pull: the pose it
just wrote gets overwritten here with the pre-write qpos values, and
the notification that would have pushed that pose into MuJoCo is
swallowed by the `pause()` below. The write is then lost without a
trace, because the closing `update_previous_world_state` rebases the
diff baseline onto what this pull just wrote. `_world_lock` is the
outermost lock in the codebase -- `modify_world` takes it before the
simulator's `_model_lock` -- so acquiring it here preserves that
order.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._last_sync_time`
- Key calls: `self._state_callback.pause`, `self._read_connections_from_qpos`, `self._world.notify_state_change`, `self._state_callback.update_previous_world_state`, `self._state_callback.resume`, `time.time`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4290 (MujocoSynchronizer.__post_init__)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_multi_sim.py:1664 (test_pose_written_during_sim_to_world_pull_reaches_the_simulator)`

#### `MujocoSynchronizer._write_6dof_to_qpos`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L4740-L4793`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L4740-L4793) (54 LOC)

```python
def _write_6dof_to_qpos(self, connection: Connection6DoF, qpos_address: int, positions: numpy.ndarray, previous_positions: numpy.ndarray, state_index: dict[Any, int]) -> None
```

**Explanation:** Pushes a `Connection6DoF`'s world-state pose into its 7-element MuJoCo free-joint `qpos` block when any of its seven DoF values differ from `previous_positions` beyond `atol=rtol=1e-4`. It composes `parent_T_connection_expression @ conn_T_child` and writes `[x, y, z, qw, qx, qy, qz]` into `_mj_data.qpos`.

**Contract (Docstring):** Push the 6DoF world state for `connection` into the MuJoCo qpos
block at `qpos_address`. No-op if the DoF values match the previous
snapshot within tolerance.

**Parameters:**
- `connection`: `Connection6DoF` — The 6DoF connection whose pose is pushed.
- `qpos_address`: `int` — Index of the free joint's 7-value qpos block.
- `positions`: `numpy.ndarray` — The current `world.state` positions.
- `previous_positions`: `numpy.ndarray` — The positions as of the last notification, compared against `positions` to decide whether to write.
- `state_index`: `dict[Any, int]` — Maps a DoF id to its column in those two arrays.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._decompose_pose_matrix`, `connection.parent_T_connection_expression.to_np`, `self._make_pose_matrix`, `numpy.array`, `Rotation.from_quat([positions[iqx], positions[iqy], positions[iqz], positions[iqw]]).as_matrix`, `Rotation.from_quat`, `numpy.allclose`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4473 (MujocoSynchronizer._write_connections_to_qpos)`

#### `MujocoSynchronizer._write_1dof_to_qpos`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L4795-L4817`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L4795-L4817) (23 LOC)

```python
def _write_1dof_to_qpos(self, connection: ActiveConnection1DOF, qpos_address: int, positions: numpy.ndarray, previous_positions: numpy.ndarray, state_index: dict[Any, int]) -> None
```

**Explanation:** Push the 1DoF world state for `connection` into the MuJoCo qpos slot
at `qpos_address`. No-op if the DoF value is unchanged.

**Parameters:**
- `connection`: `ActiveConnection1DOF` — The 1DoF connection whose value is pushed.
- `qpos_address`: `int` — Index of the joint's single qpos slot.
- `positions`: `numpy.ndarray` — The current `world.state` positions.
- `previous_positions`: `numpy.ndarray` — The positions as of the last notification, compared against `positions` to decide whether to write.
- `state_index`: `dict[Any, int]` — Maps a DoF id to its column in those two arrays.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4485 (MujocoSynchronizer._write_connections_to_qpos)`

#### `MujocoSynchronizer._on_state_change`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L4819-L4843`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L4819-L4843) (25 LOC)

```python
def _on_state_change(self) -> None
```

**Explanation:** Handles `World` state-change notifications under `World._world_lock` by comparing current `world.state.positions` against `_state_callback.previous_world_state_data`. If the DoF count changed due to a structural edit, it rebases the snapshot and returns; otherwise it pushes changed values via `_write_connections_to_qpos` and updates the previous state snapshot.

**Contract (Docstring):** Push `world.state` into `_mj_data.qpos` for every connection whose
DoF values changed since the last notification. Only non-fixed
connections that resolve to a MuJoCo joint are pushed.

Runs under `World._world_lock` so the diff against
`previous_world_state_data` and the qpos writes it produces cannot be
interleaved with `_sim_to_world` on the physics thread. Callers
that mutate `world.state` already hold the lock, and it is reentrant,
so this is free on that path.

**Returns:** `None`

**Implementation Details:**
- Key calls: `len`, `self._state_callback.update_previous_world_state`, `self._write_connections_to_qpos`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.multi_sim.MultiSimSynchronizer._on_state_change) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.multi_sim.MultiSimSynchronizer._on_state_change`

#### `MujocoSynchronizer.stop`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L4845-L4848`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L4845-L4848) (4 LOC)

```python
def stop(self)
```

**Explanation (Inherited from `semantic_digital_twin.callbacks.callback.Callback.stop`):** Stop the callback.

Should be overridden by the Subclasses. Subclasses should call super().stop()
after their own cleanup.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().stop`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.multi_sim.MultiSimSynchronizer.stop, semantic_digital_twin.callbacks.callback.ModelChangeCallback.stop, semantic_digital_twin.callbacks.callback.Callback.stop) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `semantic_digital_twin.adapters.multi_sim.MultiSimSynchronizer.stop`, `semantic_digital_twin.callbacks.callback.ModelChangeCallback.stop`, `semantic_digital_twin.callbacks.callback.Callback.stop`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_multi_sim.py:1693 (test_pose_written_during_sim_to_world_pull_reaches_the_simulator)`, `test/semantic_digital_twin_test/test_adapters/test_multi_sim.py:1774 (test_pose_write_waits_for_the_running_physics_step)`

### Class `MultiSim`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L4851-L4978`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L4851-L4978) | **Bases:** `ABC` | **Class references:** 1 prod, 0 test

Class to handle the simulation of a world using the simulator.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `simulator_class` | `ClassVar[type[BaseSimulator]]` | *(required)* | The class of the simulator to use. |
| `synchronizer_class` | `ClassVar[type[MultiSimSynchronizer]]` | *(required)* | The class of the MultiSimSynchronizer to use. |
| `builder_class` | `ClassVar[type[MultiSimBuilder]]` | *(required)* | The class of the MultiSimBuilder to use. |
| `world` | `World` | *(required)* | The simulated world. |
| `simulator` | `BaseSimulator` | *(required)* | The simulator instance. |
| `synchronizer` | `MultiSimSynchronizer` | *(required)* | The MultiSimSynchronizer instance. |
| `file_path` | `Path` | *(required)* | The file the world is saved to for the simulator to load. |
| `_scene_directory` | `tempfile.TemporaryDirectory \| None` | *(required)* | The temporary directory holding the scene file and its assets when no file path was given, removed together with this simulation; `None` otherwise. |

#### `MultiSim.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L4897-L4937`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L4897-L4937) (41 LOC)

```python
def __init__(self, world: World, headless: bool=False, step_size: float=0.001, file_path: Path | None=None, **kwargs)
```

**Explanation:** Constructs a `MultiSim` wrapper around `world` by allocating a per-instance `TemporaryDirectory` for `scene.xml` when `file_path` is omitted (avoiding collisions across parallel runs), exporting the world via `builder_class().build_world(...)`, instantiating `simulator_class`, and wiring `synchronizer_class` with `builder.element_names`.

**Contract (Docstring):** Initializes the MultiSim class.

**Parameters:**
- `world`: `World` — The world to simulate.
- `headless`: `bool` = `False` — Whether to run the simulation in headless mode.
- `step_size`: `float` = `0.001` — The step size for the simulation.
- `file_path`: `Path | None` = `None` — The file to save the world to. If not given, every simulation saves its world to its own temporary directory, so that simulations built at the same time, e.g. by parallel test workers, never overwrite each other's scene.
- `**kwargs`

**Implementation Details:**
- Mutates state: `self._scene_directory`, `self.file_path`, `self.simulator`, `self.synchronizer`, `self.world`
- Key calls: `self.synchronizer_class`, `self.simulator_class`, `str`, `builder.build_world`, `self.builder_class`, `Path`, `tempfile.TemporaryDirectory`, `type(self).__name__.lower`, `type`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `MultiSim.start_simulation`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L4939-L4948`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L4939-L4948) (10 LOC)

```python
def start_simulation(self, constraints: SimulatorConstraints | None=None)
```

**Explanation:** Starts the simulation. This will start one physics simulation thread and render it at 60Hz.

**Parameters:**
- `constraints`: `SimulatorConstraints | None` = `None` — The constraints to apply to the simulation.

**Implementation Details:**
- Key calls: `self.simulator.start`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (11 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 11)
- Test references: `test/semantic_digital_twin_test/test_adapters/test_multi_sim.py:162 (test_empty_multi_sim_in_5s)`, `test/semantic_digital_twin_test/test_adapters/test_multi_sim.py:181 (test_world_multi_sim_in_5s)`, `test/semantic_digital_twin_test/test_adapters/test_multi_sim.py:205 (test_apartment_multi_sim_in_5s)`, `test/semantic_digital_twin_test/test_adapters/test_multi_sim.py:224 (test_world_multi_sim_with_change)`, `test/semantic_digital_twin_test/test_adapters/test_multi_sim.py:322 (test_multi_sim_in_5s)` (+6 more)

#### `MultiSim.stop_simulation`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L4950-L4955`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L4950-L4955) (6 LOC)

```python
def stop_simulation(self)
```

**Explanation:** Tears down a running simulation by stopping `self.synchronizer` (unregistering world callbacks) followed by `self.simulator.stop()`. Called across `coraplex` demos and demonstrations during teardown.

**Contract (Docstring):** Stops the simulation. This will stop the physics simulation and the rendering.

**Implementation Details:**
- Key calls: `self.simulator.stop`, `self.synchronizer.stop`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 0, dynamic: 0, tests: 58)
- Cross-package callers: `coraplex/demos/coraplex_tracy_montessori_demo/mujoco_demo.py:100 (MujocoRunner.run)`, `coraplex/src/coraplex/demonstrations.py:448 (RobotDemonstration.tear_down)`
- Test references: `test/coraplex_test/conftest.py:373 (simulated_hsrb)`, `test/coraplex_test/test_designator/test_multi_stationary_robot_action_designator.py:455 (physically_simulated_block_context)`, `test/cramph_test/test_executor/test_pacer.py:128 (test_stepped_simulation_pacer_advances_the_physics_one_cycle_per_sleep)`, `test/cramph_test/test_executor/test_pacer.py:335 (test_waiting_covers_the_servos_moving_a_robots_base)`, `test/experiments_test/live_session_test/conftest.py:111 (pendulum_session)` (+53 more)

#### `MultiSim.pause_simulation`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L4957-L4962`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L4957-L4962) (6 LOC)

```python
def pause_simulation(self)
```

**Explanation:** Pauses the simulation. This will pause the physics simulation but not the rendering.

**Implementation Details:**
- Key calls: `self.simulator.pause`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `MultiSim.unpause_simulation`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L4964-L4969`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L4964-L4969) (6 LOC)

```python
def unpause_simulation(self)
```

**Explanation:** Unpauses the simulation. This will unpause the physics simulation.

**Implementation Details:**
- Key calls: `self.simulator.unpause`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `MultiSim.reset_simulation`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L4971-L4975`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L4971-L4975) (5 LOC)

```python
def reset_simulation(self)
```

**Explanation:** Resets the simulation. This will reset the physics simulation to the initial state.

**Implementation Details:**
- Key calls: `self.simulator.reset`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `MultiSim.is_running`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L4977-L4978`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L4977-L4978) (2 LOC)

```python
def is_running(self)
```

**Explanation:** Returns `True` if `self.simulator.state` equals `SimulatorState.RUNNING`, otherwise `False`.

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/coraplex_test/test_demonstrations.py:167 (RecordingDemonstration.run_plan_body)`

### Class `MujocoSimulationSnapshot`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L4982-L5004`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L4982-L5004) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 7 prod, 0 test

One moment of a MuJoCo simulation and of the world it simulates, from which
`MujocoSim.restore_snapshot` lets the simulation continue again.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `physics_state` | `NDArray[numpy.float64]` | *(required)* | The simulator's integration state: positions, velocities, controls, simulated time and every other quantity the integrator carries from one step to the next, laid out as MuJoCo's `mjSTATE_INTEGRATION`. |
| `world_state` | `NDArray[numpy.float64]` | *(required)* | The world's state at that moment: one row per member of `Derivatives`, one column per degree of freedom. |
| `servo_commands` | `MujocoServoCommands` | *(required)* | What the actuators were commanded to at that moment. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MujocoSim`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L5007-L5103`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L5007-L5103) | **Bases:** `MultiSim` | **Class references:** 20 prod, 50 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `simulator_class` | `ClassVar[type[BaseSimulator]]` | `MujocoSimulator` |  |
| `synchronizer_class` | `ClassVar[type[MultiSimSynchronizer]]` | `MujocoSynchronizer` |  |
| `builder_class` | `ClassVar[type[MultiSimBuilder]]` | `MujocoBuilder` |  |
| `simulator` | `MujocoSimulator` | *(required)* |  |
| `synchronizer` | `MujocoSynchronizer` | *(required)* |  |

#### `MujocoSim.start_stepped_simulation`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L5014-L5030`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L5014-L5030) (17 LOC)

```python
def start_stepped_simulation(self) -> None
```

**Explanation:** Starts MuJoCo in deterministic lockstep mode without background physics or render threads, raising `SimulationAlreadyRunningError` if already running. It sets `synchronizer.sync_rate_hz` to `UNTHROTTLED_SYNC_RATE_HZ`, starts the simulator non-threaded, and initializes actuator targets from the current world state via `command_actuators_from_world_state()`. Actively used by `coraplex` and live sessions.

**Contract (Docstring):** Start the simulation without a physics thread: the physics advances only in
`step_simulation`, so a controller can drive the world between steps, in
lockstep with the physics, and reads the world back after every step rather
than at the synchronizer's throttled rate.

Every servo is handed the position its joint currently holds in the world, so
nothing rushes towards zero the moment the physics starts.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.synchronizer.command_actuators_from_world_state`, `self.simulator.start`, `SimulationAlreadyRunningError`
- Raises: `SimulationAlreadyRunningError` (If the simulation is already running.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 0, dynamic: 0, tests: 47)
- Cross-package callers: `.claude/skills/cram-live-session/templates/robocasa_session.py:41 (<module>)`, `coraplex/demos/coraplex_tracy_montessori_demo/mujoco_demo.py:83 (MujocoRunner.run)`, `coraplex/src/coraplex/demonstrations.py:389 (RobotDemonstration.start_simulation)`
- Test references: `test/coraplex_test/conftest.py:371 (simulated_hsrb)`, `test/coraplex_test/test_designator/test_multi_stationary_robot_action_designator.py:453 (physically_simulated_block_context)`, `test/cramph_test/test_executor/test_pacer.py:120 (test_stepped_simulation_pacer_advances_the_physics_one_cycle_per_sleep)`, `test/cramph_test/test_executor/test_pacer.py:317 (test_waiting_covers_the_servos_moving_a_robots_base)`, `test/experiments_test/live_session_test/conftest.py:99 (pendulum_session)` (+42 more)

#### `MujocoSim.step_simulation`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L5032-L5044`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L5032-L5044) (13 LOC)

```python
def step_simulation(self, duration: timedelta) -> None
```

**Explanation:** Advances a stepped MuJoCo simulation by `duration` simulated seconds (`round(duration.total_seconds() / step_size)` calls to `self.simulator.step()`) and refreshes the viewer via `self.simulator.render()`, raising `SimulationNotStartedError` if the simulator is not running. Actively used by `cramph.executor.SteppedSimulationPacer` and `coraplex`.

**Contract (Docstring):** Advance the physics of a simulation started with
`start_stepped_simulation` and refresh the viewer.

**Parameters:**
- `duration`: `timedelta` — How much simulated time to advance.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.simulator.render`, `range`, `round`, `duration.total_seconds`, `self.simulator.step`, `SimulationNotStartedError`
- Raises: `SimulationNotStartedError` (If the simulation is not running.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (4 sites) (cross-pkg: 4, intra-pkg: 0, dynamic: 0, tests: 49)
- Cross-package callers: `.claude/skills/cram-live-session/templates/robocasa_session.py:42 (<module>)`, `coraplex/demos/coraplex_tracy_montessori_demo/mujoco_demo.py:85 (MujocoRunner.run)`, `coraplex/src/coraplex/demonstrations.py:390 (RobotDemonstration.start_simulation)`, `cramph/src/cramph/executor.py:176 (SteppedSimulationPacer.sleep)`
- Test references: `test/cramph_test/test_executor/test_pacer.py:330 (test_waiting_covers_the_servos_moving_a_robots_base)`, `test/giskardpy_test/test_executor/test_mujoco_live_control.py:90 (test_the_simulated_arm_reaches_the_pose_giskard_commands_live)`, `test/semantic_digital_twin_test/test_adapters/test_mujoco_differential_drive.py:114 (_drive_at)`, `test/semantic_digital_twin_test/test_adapters/test_mujoco_differential_drive.py:110 (_drive_at)`, `test/semantic_digital_twin_test/test_adapters/test_mujoco_entity_names.py:394 (test_equally_named_boxes_each_fall_from_their_own_height)` (+44 more)

#### `MujocoSim.take_snapshot`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L5046-L5065`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L5046-L5065) (20 LOC)

```python
def take_snapshot(self) -> MujocoSimulationSnapshot
```

**Explanation:** Captures a `MujocoSimulationSnapshot` under both `World._world_lock` and `simulator._model_lock`, recording MuJoCo's `mjSTATE_INTEGRATION` physics vector via `mujoco.mj_getState`, all `Derivatives` rows of `world.state`, and `synchronizer.servo_commands`. Used by `experiments.live_session.LiveSession` for checkpointing and replay.

**Returns:** `MujocoSimulationSnapshot` — The current moment of the simulation and its world, for `restore_snapshot` to continue from later.

**Implementation Details:**
- Key calls: `numpy.empty`, `mujoco.mj_getState`, `MujocoSimulationSnapshot`, `numpy.stack`, `self.world.state.get_derivative`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 0, dynamic: 0, tests: 3)
- Cross-package callers: `experiments/src/experiments/live_session/session.py:154 (LiveSession.take_snapshot)`, `experiments/src/experiments/live_session/session.py:180 (LiveSession.perform)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_mujoco_snapshots.py:34 (test_a_restored_snapshot_puts_the_joint_back_where_it_was)`, `test/semantic_digital_twin_test/test_adapters/test_mujoco_snapshots.py:64 (test_continuing_from_a_restored_snapshot_repeats_what_followed_it)`, `test/semantic_digital_twin_test/test_adapters/test_mujoco_snapshots.py:90 (test_a_snapshot_of_a_differently_built_simulation_is_refused)`

#### `MujocoSim.restore_snapshot`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L5067-L5094`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L5067-L5094) (28 LOC)

```python
def restore_snapshot(self, *, snapshot: MujocoSimulationSnapshot) -> None
```

**Explanation:** Restores both the `World` and MuJoCo physics engine to a previously captured `MujocoSimulationSnapshot`, raising `SnapshotDoesNotFitSimulationError` if state dimensions do not match the current simulation. Under `World._world_lock` and `_model_lock`, it restores world/servo state via `synchronizer.restore_world_state`, loads `physics_state` with `mujoco.mj_setState(..., mjSTATE_INTEGRATION)`, and runs `mujoco.mj_forward` to recompute derived quantities.

**Contract (Docstring):** Put the simulation and its world back to the moment of a snapshot, so that the
physics continues from there exactly as it did after the snapshot was taken.

**Parameters:**
- `snapshot`: `MujocoSimulationSnapshot` — A snapshot taken of this simulation by `take_snapshot`.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.synchronizer.restore_world_state`, `mujoco.mj_setState`, `mujoco.mj_forward`, `len`, `SnapshotDoesNotFitSimulationError`
- Raises: `SnapshotDoesNotFitSimulationError` (If the snapshot was taken of a simulation built from a different world.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 0, dynamic: 0, tests: 3)
- Cross-package callers: `experiments/src/experiments/live_session/session.py:169 (LiveSession.restore_snapshot)`, `experiments/src/experiments/live_session/session.py:194 (LiveSession.revert_last_cell)`, `experiments/src/experiments/live_session/session.py:209 (LiveSession.replay)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_mujoco_snapshots.py:40 (test_a_restored_snapshot_puts_the_joint_back_where_it_was)`, `test/semantic_digital_twin_test/test_adapters/test_mujoco_snapshots.py:71 (test_continuing_from_a_restored_snapshot_repeats_what_followed_it)`, `test/semantic_digital_twin_test/test_adapters/test_mujoco_snapshots.py:92 (test_a_snapshot_of_a_differently_built_simulation_is_refused)`

#### `MujocoSim._physics_state_size`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:L5097-L5103`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py#L5097-L5103) (7 LOC)

```python
@property
def _physics_state_size(self) -> int
```

**Explanation:** The number of values in the simulator's integration state.

**Returns:** `int` — Returns `mujoco.mj_stateSize(self.simulator._mj_model, mujoco.mjtState.mjSTATE_INTEGRATION)`.

**Implementation Details:**
- Key calls: `mujoco.mj_stateSize`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:5052 (MujocoSim.take_snapshot)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:5077 (MujocoSim.restore_snapshot)`
