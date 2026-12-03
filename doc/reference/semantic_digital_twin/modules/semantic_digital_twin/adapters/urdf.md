[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.adapters.urdf`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/urdf.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/urdf.py) (502 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 1 classes, 2 top-level functions, 12 total functions/methods (12 active, 0 test-only, 0 unreferenced)

## Overview

Implements `URDFParser`, `urdf_joint_axis`, and `urdf_joint_to_limits` to parse `.urdf` and `.xacro` robot/environment descriptions (including mimic joints, safety limits, inertials, meshes, and materials) into `World` instances; widely used across CRAM.

> **Module docstring:** Reading URDF files into worlds.

## Contents

- **Top-Level Functions:** [`urdf_joint_axis`](#urdf_joint_axis), [`urdf_joint_to_limits`](#urdf_joint_to_limits)
- **Classes:** [`URDFParser`](#class-urdfparser) (10 methods)

## Top-Level Functions

### `urdf_joint_axis`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/urdf.py:L74-L92`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/urdf.py#L74-L92) (19 LOC)

```python
def urdf_joint_axis(urdf_joint: urdfpy.Joint) -> list[float]
```

**Explanation:** The axis a URDF joint moves along, as the unit vector the connections expect.

URDF normalizes the axis it is given. A joint that declares no axis is rejected
rather than given a default, so a description is read as written.

**Parameters:**
- `urdf_joint`: `urdfpy.Joint` — The URDF joint to read the axis of.

**Returns:** `list[float]` — The joint's axis as a unit vector.

**Implementation Details:**
- Key calls: `(axis / norm).tolist`, `ZeroLengthURDFJointAxisError`, `np.linalg.norm`, `np.asarray`, `MissingURDFJointAxisError`
- Raises: `MissingURDFJointAxisError`; `ZeroLengthURDFJointAxisError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/urdf.py:230 (URDFParser.create_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/urdf.py:341 (URDFParser.parse_joint)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/urdf.py:337 (URDFParser.parse_joint)`

### `urdf_joint_to_limits`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/urdf.py:L95-L134`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/urdf.py#L95-L134) (40 LOC)

```python
def urdf_joint_to_limits(urdf_joint: urdfpy.Joint) -> DegreeOfFreedomLimits[float]
```

**Explanation:** Converts a `urdfpy.Joint`'s `<limit>` and `<safety_controller>` tags into `DegreeOfFreedomLimits[float]`. Continuous joints omit position bounds; other joints clamp `[lower, upper]` to the tighter of hard limits and soft safety-controller limits; negative velocity limits raise `NegativeConnectionVelocity`.

**Contract (Docstring):** Maps the URDF joint specifications to lower and upper joint limits, including
position and velocity constraints. Mimics and safety controller parameters are also
considered when determining the limits.

**Parameters:**
- `urdf_joint`: `urdfpy.Joint` — A URDF (Unified Robot Description Format) joint object which contains the joint's type, limits, safety controller, and mimic information.

**Returns:** `DegreeOfFreedomLimits[float]` — The limits of the joint's position and velocity.

**Implementation Details:**
- Key calls: `DegreeOfFreedomLimits.from_position_range_and_speed`, `NegativeConnectionVelocity`, `getattr`, `max`, `min`
- Raises: `NegativeConnectionVelocity`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/urdf.py:321 (URDFParser.parse_joint)`

## Classes

### Class `URDFParser`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/urdf.py:L138-L502`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/urdf.py#L138-L502) | **Bases:** `WorldModelParser` | **Decorators:** `@dataclass` | **Class references:** 38 prod, 50 test

Class to parse URDF files to worlds.

Must set either urdf or file_path.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `urdf` | `str` | *(required)* | The URDF string. |
| `prefix` | `str \| None` | `None` | The prefix for every name used in this world. |
| `path_resolver` | `PathResolver` | `field(default_factory=CompositePathResolver)` | The path resolver to use for resolving URIs in the URDF file. |

#### `URDFParser.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/urdf.py:L160-L164`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/urdf.py#L160-L164) (5 LOC)

```python
def __post_init__(self)
```

**Explanation:** Preprocesses the raw URDF string via `hacky_urdf_parser_fix`, parses it with `urdfpy.URDF.from_xml_string`, and defaults `self.prefix` to the robot name extracted by `robot_name_from_urdf_string` when omitted.

**Implementation Details:**
- Mutates state: `self.parsed`, `self.prefix`, `self.urdf`
- Key calls: `robot_name_from_urdf_string`, `urdfpy.URDF.from_xml_string`, `hacky_urdf_parser_fix`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `URDFParser.from_file`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/urdf.py:L167-L195`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/urdf.py#L167-L195) (29 LOC)

```python
@classmethod
def from_file(cls, file_path: str, prefix: str | None=None, path_resolver: PathResolver | None=None, use_visual_as_collision_backup: bool=False) -> URDFParser
```

**Explanation:** Constructs a `URDFParser` from a `.urdf` or `.xacro` file path, delegating `.xacro` paths to `from_xacro`. Otherwise it resolves `file_path` via `path_resolver` (defaulting to `CompositePathResolver`), reads the XML while suppressing noisy parser stdout/stderr, and attaches `path_resolver` to the returned parser. Actively used across `coraplex`, `giskardpy`, `robokudo`, and `experiments`.

**Inherited Contract (`semantic_digital_twin.world_source.WorldModelParser.from_file`):** Create a parser for the world described by a file.

**Parameters:**
- `file_path`: `str` — The path or resource URI (such as `package://`) of the file to parse.
- `prefix`: `str | None` = `None` — The prefix for every name used in the parsed world.
- `path_resolver`: `PathResolver | None` = `None`
- `use_visual_as_collision_backup`: `bool` = `False`

**Returns:** `URDFParser` — The parser for the described world.

**Implementation Details:**
- Key calls: `cls`, `open`, `suppress_stdout_stderr`, `file.read`, `path_resolver.resolve`, `CompositePathResolver`, `file_path.endswith`, `cls.from_xacro`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (12 sites) (cross-pkg: 12, intra-pkg: 8, dynamic: 0, tests: 40)
- Overrides: `semantic_digital_twin.world_source.WorldModelParser.from_file`
- Cross-package callers: `coraplex/demos/coraplex_real_tracy/demo.py:82 (<module>)`, `coraplex/demos/coraplex_tracy_montessori_demo/demo.py:318 (MontessoriScene.build_world)`, `coraplex/src/coraplex/testing.py:102 (setup_world)`, `coraplex/src/coraplex/testing.py:105 (setup_world)`, `coraplex/src/coraplex/training_environments/training_environment.py:188 (MoveToReachTrainingEnvironment.setup_world)`, `experiments/src/experiments/graph_of_convex_sets_experiments.py:308 (GraphOfConvexSetsFreespaceBenchmark.for_urdf)` (+6 more)
- Intra-package callers: `semantic_digital_twin/scripts/new_robot_integration_helper.py:17 (<module>)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/loader.py:87 (PartNetMobilityDatasetLoader.load)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/utils.py:46 (create_hsrb_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:1364 (AbstractRobot.from_description)`, `semantic_digital_twin/src/semantic_digital_twin/specifications/robots.py:125 (RobotSpecification.specify_real_robot)`, `semantic_digital_twin/src/semantic_digital_twin/specifications/worlds.py:70 (WorldSpecification.from_urdf)` (+2 more)
- Test references: `test/conftest.py:540 (world_with_urdf_factory)`, `test/conftest.py:612 (tracy_world)`, `test/conftest.py:646 (daisy_world)`, `test/conftest.py:681 (_apartment_world_setup)`, `test/conftest.py:932 (kitchen_world)` (+35 more)

#### `URDFParser.from_xacro`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/urdf.py:L198-L225`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/urdf.py#L198-L225) (28 LOC)

```python
@classmethod
def from_xacro(cls, xacro_path: str, prefix: str | None=None, mappings: dict[str, str] | None=None, use_visual_as_collision_backup: bool=False) -> URDFParser
```

**Explanation:** Resolves `xacro_path` via `CompositePathResolver`, expands it into a URDF XML string using `xacro.process_file` with optional `mappings` (substitution arguments), and returns an initialized `URDFParser`.

**Contract (Docstring):** Creates a parser from a xacro file by expanding it to URDF.

The xacro file is resolved and processed into a URDF string, applying the given
substitution arguments, before constructing the parser.

**Parameters:**
- `xacro_path`: `str` — The path to the xacro file to expand.
- `prefix`: `str | None` = `None` — The prefix for every name used in this world.
- `mappings`: `dict[str, str] | None` = `None` — The xacro substitution arguments to apply during expansion (the `arg` values, e.g. `{"ur_type": "ur5"}`).
- `use_visual_as_collision_backup`: `bool` = `False` — Whether a link that describes no collision geometry collides with its visual geometry instead.

**Returns:** `URDFParser` — A parser for the world described by the expanded xacro file.

**Implementation Details:**
- Key calls: `URDFParser`, `process_file(xacro_path, mappings=mappings).toxml`, `process_file`, `CompositePathResolver().resolve`, `CompositePathResolver`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/urdf.py:175 (URDFParser.from_file)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_urdf.py:330 (test_xacro)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_semantic_annotations.py:380 (test_minimal_robot_annotation)`

#### `URDFParser.create_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/urdf.py:L227-L260`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/urdf.py#L227-L260) (34 LOC)

```python
def create_world(self) -> World
```

**Explanation:** Builds a `World` from `self.parsed` by validating screw joint axes, parsing every `urdfpy.Link` into a `Body` prefixed with the robot name, locating the root link, and adding all non-mimic joints before mimic joints inside `world.modify_world()` so mimicked DoFs already exist. Actively used across `coraplex`, `giskardpy`, `robokudo`, and `experiments`.

**Inherited Contract (`semantic_digital_twin.world_source.WorldSource.create_world`):** Create the world this source describes.

Every call creates a new world, so no two results share a world entity
identifier.

**Returns:** `World` — The created world.

**Implementation Details:**
- Key calls: `world.modify_world`, `world.add_kinematic_structure_entity`, `mimic_joints.append`, `main_joints.append`, `self.parse_joint`, `parsed_joints.append`, `world.add_connection`, `World`, `self.parsed.get_root`, `self.parse_link` (+3 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (12 sites) (cross-pkg: 12, intra-pkg: 5, dynamic: 1, tests: 41)
- Overrides: `semantic_digital_twin.world_source.WorldSource.create_world`
- Cross-package callers: `coraplex/demos/coraplex_real_tracy/demo.py:82 (<module>)`, `coraplex/demos/coraplex_tracy_montessori_demo/demo.py:318 (MontessoriScene.build_world)`, `coraplex/src/coraplex/testing.py:102 (setup_world)`, `coraplex/src/coraplex/testing.py:105 (setup_world)`, `coraplex/src/coraplex/training_environments/training_environment.py:189 (MoveToReachTrainingEnvironment.setup_world)`, `experiments/src/experiments/graph_of_convex_sets_experiments.py:308 (GraphOfConvexSetsFreespaceBenchmark.for_urdf)` (+6 more)
- Intra-package callers: `semantic_digital_twin/scripts/new_robot_integration_helper.py:17 (<module>)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/loader.py:87 (PartNetMobilityDatasetLoader.load)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/utils.py:47 (create_hsrb_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:1364 (AbstractRobot.from_description)`, `semantic_digital_twin/src/semantic_digital_twin/testing.py:320 (pr2_world)`
- Test references: `test/conftest.py:547 (world_with_urdf_factory)`, `test/conftest.py:613 (tracy_world)`, `test/conftest.py:647 (daisy_world)`, `test/conftest.py:681 (_apartment_world_setup)`, `test/conftest.py:933 (kitchen_world)` (+36 more)

#### `URDFParser.parse_joint`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/urdf.py:L262-L345`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/urdf.py#L262-L345) (84 LOC)

```python
def parse_joint(self, joint: urdfpy.Joint, parent: Body, child: Body, world: World, prefix: str) -> Connection
```

**Explanation:** Translates a `urdfpy.Joint` between `parent` and `child` into a `FixedConnection`, `Connection6DoF`, or 1-DoF `ScrewAxisConnection` with `parent_T_connection` from `joint.origin`. For 1-DoF joints it resolves mimic `multiplier`/`offset` and shared `DegreeOfFreedom` lookup/creation (with `urdf_joint_to_limits`), joint dynamics, and prismatic or revolute screw axis.

**Contract (Docstring):** Parses a given URDF joint and creates a corresponding connection object.

The function processes the provided joint data, extracting necessary information
including translation offsets, rotation offsets, connection type, and relevant
joint limits. It maps URDF joint types to predefined connection types and either
retrieves or creates a degree of freedom (DOF) in the world context. It
generates and returns a connection object representing the relationship between
a parent and a child body.

**Parameters:**
- `joint`: `urdfpy.Joint` — The URDF joint to be parsed.
- `parent`: `Body` — The parent body to be connected by the joint.
- `child`: `Body` — The child body to be connected by the joint.
- `world`: `World` — The world instance containing degrees of freedom.
- `prefix`: `str` — The prefix for naming connections and DOFs.

**Returns:** `Connection` — A connection object representing the parsed joint.

**Implementation Details:**
- Key calls: `connection_type`, `self.parse_dynamics`, `ScrewAxisConnection.create_prismatic_screw_axis`, `Vector3`, `urdf_joint_axis`, `ScrewAxisConnection.create_revolute_screw_axis`, `DegreeOfFreedom`, `urdf_joint_to_limits`, `world.add_degree_of_freedom`, `world.get_degree_of_freedom_by_name` (+6 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/urdf.py:255 (URDFParser.create_world)`

#### `URDFParser.parse_dynamics`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/urdf.py:L347-L366`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/urdf.py#L347-L366) (20 LOC)

```python
def parse_dynamics(self, joint: urdfpy.Joint) -> JointDynamics
```

**Explanation:** Parses the dynamic properties of a URDF joint.

Properties the joint leaves undeclared keep their default. URDF has no notion of
an armature, which models the rotor inertia of a transmission, so that one is
always left to the simulator.

**Parameters:**
- `joint`: `urdfpy.Joint` — The URDF joint whose `dynamics` element is parsed.

**Returns:** `JointDynamics` — The dynamic properties of the joint.

**Implementation Details:**
- Key calls: `JointDynamics`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/urdf.py:334 (URDFParser.parse_joint)`

#### `URDFParser.parse_link`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/urdf.py:L368-L388`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/urdf.py#L368-L388) (21 LOC)

```python
def parse_link(self, link: urdfpy.Link, parent_frame: PrefixedName) -> Body
```

**Explanation:** Parses a URDF link to a link object.

**Parameters:**
- `link`: `urdfpy.Link` — The URDF link to parse.
- `parent_frame`: `PrefixedName` — The parent frame of the link, used for transformations of collisions and visuals.

**Returns:** `Body` — The parsed link object.

**Implementation Details:**
- Key calls: `self.parse_inertial`, `self.parse_geometry`, `Body`, `PrefixedName`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/urdf.py:234 (URDFParser.create_world)`

#### `URDFParser.parse_inertial`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/urdf.py:L390-L425`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/urdf.py#L390-L425) (36 LOC)

```python
def parse_inertial(self, link: urdfpy.Link, body: Body) -> Inertial | None
```

**Explanation:** Parses a `urdfpy.Link`'s `<inertial>` block into an `Inertial` in the link frame, returning `None` if absent. It rotates the inertia tensor from the inertial origin frame into the link frame via `R @ I @ R.T` using `RotationMatrix.from_rpy` and returns `Inertial` with mass, center-of-mass `Point3`, and rotated `InertiaTensor`.

**Contract (Docstring):** Parses the inertial properties of a URDF link.

URDF expresses the inertia tensor in the inertial frame of the link, so it is
rotated into the link frame, which is the frame `Inertial` expects.

**Parameters:**
- `link`: `urdfpy.Link` — The URDF link whose `inertial` element is parsed.
- `body`: `Body` — The body the properties belong to, used as their reference frame.

**Returns:** `Inertial | None` — The inertial properties, or `None` if the link declares none.

**Implementation Details:**
- Key calls: `Inertial`, `Point3`, `InertiaTensor`, `RotationMatrix.from_rpy(*roll_pitch_yaw).to_np`, `RotationMatrix.from_rpy`, `InertiaTensor.from_values`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/urdf.py:385 (URDFParser.parse_link)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_urdf.py:317 (test_inertia_tensor_is_expressed_in_the_link_frame)`

#### `URDFParser.parse_geometry`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/urdf.py:L427-L469`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/urdf.py#L427-L469) (43 LOC)

```python
def parse_geometry(self, geometry: list[urdfpy.Collision] | list[urdfpy.Visual], body: Body) -> ShapeCollection
```

**Explanation:** Converts a list of `urdfpy.Collision` or `urdfpy.Visual` elements into a `ShapeCollection` referenced to `body`. It maps `Box`, `Sphere`, `Cylinder`, and `Mesh` (resolving filenames via `self.path_resolver` and raising `ValueError` if missing), and applies optional material colors via `self.color_of`.

**Contract (Docstring):** Parses a URDF geometry to the corresponding shapes.

**Parameters:**
- `geometry`: `list[urdfpy.Collision] | list[urdfpy.Visual]` — The URDF geometry to parse either the collisions of visuals.'
- `body`: `Body` — The body of the geometry, used for back referencing.

**Returns:** `ShapeCollection` — A List of shapes corresponding to the URDF geometry.

**Implementation Details:**
- Key calls: `ShapeCollection`, `enumerate`, `HomogeneousTransformationMatrix.from_xyz_rpy`, `isinstance`, `Box`, `Scale`, `Sphere`, `Cylinder`, `ValueError`, `Mesh` (+3 more)
- Raises: `ValueError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/urdf.py:379 (URDFParser.parse_link)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/urdf.py:380 (URDFParser.parse_link)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/urdf.py:382 (URDFParser.parse_link)`

#### `URDFParser.color_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/urdf.py:L471-L502`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/urdf.py#L471-L502) (32 LOC)

```python
def color_of(self, geometry_element: urdfpy.Visual | urdfpy.Collision, shape: Shape) -> Color | None
```

**Explanation:** Determines the `Color` for a URDF visual geometry element (returning `None` for collisions or untinted materials) by checking inline `material.color` first and falling back to top-level `self.parsed.materials` by name. Returns `None` for textured `Mesh` shapes so embedded mesh textures are preserved.

**Parameters:**
- `geometry_element`: `urdfpy.Visual | urdfpy.Collision` — A visual or collision element of the description.
- `shape`: `Shape` — The shape parsed from the element.

**Returns:** `Color | None` — The color the element's material gives the shape: the material's own color, else the color of the description's material of that name. `None` if the element gives it no color, as a collision element and an element without a colored material do, and for a mesh whose file paints itself, which keeps its own look as a viewer of the description shows it.

**Implementation Details:**
- Key calls: `isinstance`, `Color.from_rgba`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/urdf.py:465 (URDFParser.parse_geometry)`
