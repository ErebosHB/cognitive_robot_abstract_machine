[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.adapters.mjcf`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py) (967 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 1 classes, 0 top-level functions, 20 total functions/methods (20 active, 0 test-only, 0 unreferenced)

## Overview

Implements `MJCFParser` to parse MuJoCo `MjSpec` models into `World` instances, preserving nested `<frame>` transforms, geoms with contact/texture properties, inertials, joints/mimics, tendons, equalities, actuators, cameras, and lights.

> **Module docstring:** Parsing of MuJoCo MJCF files into a world.

## Contents

- **Classes:** [`MJCFParser`](#class-mjcfparser) (20 methods)

## Classes

### Class `MJCFParser`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py:L87-L967`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py#L87-L967) | **Bases:** `WorldModelParser` | **Decorators:** `@dataclass` | **Class references:** 10 prod, 46 test

Class to parse an MJCF file and convert it into a World object.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `file_path` | `str` | *(required)* | The file path of the scene. |
| `mimic_joints` | `dict[str, str]` | `field(default_factory=dict)` | A dictionary mapping joint names to the names of the joints they mimic. |
| `prefix` | `str \| None` | `None` | The prefix for every name used in this world. |
| `default_joint_velocity_limit` | `float` | `1.0` | Velocity magnitude every limited joint is parsed with, in radian or meter per second.  MJCF describes no velocity limit on a joint, so one is supplied here, applied symmetrically about zero the way `semantic_digital_twin.adapters.urdf` reads the URDF limit. |

#### `MJCFParser.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py:L117-L132`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py#L117-L132) (16 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Resolves the package URIs of the file and its meshes and loads the MuJoCo spec.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.file_path`, `self.prefix`, `self.spec`
- Key calls: `mesh.file.startswith`, `package_uri_resolver.resolve`, `mesh.file.removeprefix('package:').lstrip`, `mesh.file.removeprefix`, `mujoco.MjSpec.from_file`, `os.path.basename(self.file_path).split`, `os.path.basename`, `package_uri_resolver.supports`, `PackageUriResolver`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `MJCFParser.resolved_document`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py:L135-L143`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py#L135-L143) (9 LOC)

```python
@cached_property
def resolved_document(self) -> ET.Element
```

**Explanation:** The scene's XML document with its includes and defaults resolved, as MuJoCo
writes it back out.

> **Warning:** Building it compiles the whole scene, loading every mesh and
    texture the scene refers to.

**Returns:** `ET.Element` — Returns `ET.fromstring(self.spec.to_xml())`.

**Implementation Details:**
- Key calls: `ET.fromstring`, `self.spec.to_xml`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py:928 (MJCFParser.parse_tendons)`

#### `MJCFParser.from_file`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py:L146-L169`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py#L146-L169) (24 LOC)

```python
@classmethod
def from_file(cls, file_path: str, prefix: str | None=None, mimic_joints: dict[str, str] | None=None, use_visual_as_collision_backup: bool=False) -> Self
```

**Explanation:** Creates a parser for a scene file.

**Parameters:**
- `file_path`: `str` — The path of the file to parse.
- `prefix`: `str | None` = `None` — The prefix for every name used in this world.
- `mimic_joints`: `dict[str, str] | None` = `None` — A mapping of joint names to the names of the joints they mimic.
- `use_visual_as_collision_backup`: `bool` = `False` — Whether a body with no geom that takes part in contact collides with the geoms it does have.

**Returns:** `Self` — A parser for the world described by that file.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 10)
- Overrides: `semantic_digital_twin.world_source.WorldModelParser.from_file`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py:126 (MJCFParser.__post_init__)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_mjcf.py:63 (test_from_file_carries_the_parsing_parameters)`, `test/semantic_digital_twin_test/test_adapters/test_mjcf.py:73 (test_from_file_defaults_the_prefix_to_the_file_name)`, `test/semantic_digital_twin_test/test_adapters/test_mjcf.py:224 (test_a_geom_offers_only_the_friction_its_contact_dimensions_let_act)`, `test/semantic_digital_twin_test/test_adapters/test_mjcf.py:232 (test_visual_only_geom_is_not_a_collision_shape_by_default)`, `test/semantic_digital_twin_test/test_adapters/test_mjcf.py:242 (test_visual_geometry_stands_in_when_a_body_has_no_collision_geometry)` (+5 more)

#### `MJCFParser.from_xml_string`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py:L172-L190`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py#L172-L190) (19 LOC)

```python
@classmethod
def from_xml_string(cls, xml_string: str, use_visual_as_collision_backup: bool=False) -> Self
```

**Explanation:** Creates a parser for a scene held in memory, by way of a temporary file.

**Parameters:**
- `xml_string`: `str` — The MJCF document to parse.
- `use_visual_as_collision_backup`: `bool` = `False` — Whether a body with no geom that takes part in contact collides with the geoms it does have.

**Returns:** `Self` — A parser for the world described by that document.

**Implementation Details:**
- Key calls: `cls`, `os.fdopen`, `f.write`, `tempfile.mkstemp`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 1, tests: 5)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py:303 (RoboCasaDatasetLoader.load_kitchen)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py:389 (RoboCasaDatasetLoader.load_task_from_environment)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py:553 (RoboCasaDatasetLoader.load_kitchen_appliance)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_mjcf.py:150 (test_joint_position_limits_are_python_floats)`, `test/semantic_digital_twin_test/test_adapters/test_mjcf.py:176 (test_light_is_parsed_and_attached_to_its_parent_body)`, `test/semantic_digital_twin_test/test_robocasa/test_semantics.py:111 (test_mjcf_document_from_element_copy_is_parseable_by_mjcf_parser)`, `test/semantic_digital_twin_test/test_robocasa/test_semantics.py:139 (test_parse_robosuite_mjcf_excludes_default_group_geoms_from_visuals)`, `test/semantic_digital_twin_test/test_robocasa/test_semantics.py:155 (test_parse_robosuite_mjcf_keeps_default_group_geoms_collidable)`

#### `MJCFParser.create_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py:L192-L219`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py#L192-L219) (28 LOC)

```python
def create_world(self) -> World
```

**Explanation:** Orchestrates full conversion of a MuJoCo `MjSpec` (`self.spec`) into a `World` inside a single `world.modify_world()` transaction. After naming unnamed bodies, it parses equalities and tendons first, creates the root `worldbody` with its geoms, recursively parses all child bodies (`parse_body`), adds joints and fixed connections (`parse_joints`), and finally attaches cameras, lights, and actuators.

**Inherited Contract (`semantic_digital_twin.world_source.WorldSource.create_world`):** Create the world this source describes.

Every call creates a new world, so no two results share a world entity
identifier.

**Returns:** `World` — The created world.

**Implementation Details:**
- Mutates state: `self.world`
- Key calls: `self.world.modify_world`, `self.parse_equalities`, `self.parse_tendons`, `Body`, `PrefixedName`, `self.world.add_body`, `self._apply_geoms_to_body`, `self.parse_body`, `self.parse_joints`, `self.parse_camera` (+4 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 39)
- Overrides: `semantic_digital_twin.world_source.WorldSource.create_world`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py:163 (_parse_robosuite_mjcf)`, `semantic_digital_twin/src/semantic_digital_twin/robots/tiago.py:1211 (TiagoMujoco.from_description)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_mjcf.py:80 (test_parsing_twice_yields_independent_worlds)`, `test/semantic_digital_twin_test/test_adapters/test_mjcf.py:81 (test_parsing_twice_yields_independent_worlds)`, `test/semantic_digital_twin_test/test_adapters/test_mjcf.py:92 (test_table_parsing)`, `test/semantic_digital_twin_test/test_adapters/test_mjcf.py:104 (test_kitchen_parsing)`, `test/semantic_digital_twin_test/test_adapters/test_mjcf.py:112 (test_apartment_parsing)` (+34 more)

#### `MJCFParser._name_unnamed_bodies`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py:L221-L234`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py#L221-L234) (14 LOC)

```python
def _name_unnamed_bodies(self) -> None
```

**Explanation:** Name every unnamed body of the scene after its parent, uniquely, since the world
tells its bodies apart by name.

**Returns:** `None`

**Implementation Details:**
- Key calls: `taken.add`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py:195 (MJCFParser.create_world)`

#### `MJCFParser._compose_frame_chain`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py:L237-L274`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py#L237-L274) (38 LOC)

```python
@staticmethod
def _compose_frame_chain(entity: mujoco.MjsBody | mujoco.MjsGeom) -> HomogeneousTransformationMatrix
```

**Explanation:** Walks up an MJCF entity's nested `<frame>` parent chain (`entity.frame`) and multiplies their normalized quaternion/position transforms from outermost to innermost. Because `MJCFParser` inspects the uncompiled `mujoco.MjSpec` rather than a compiled `MjModel`, this recovers the exact `body_T_leafFrame` transform that MuJoCo otherwise folds during compilation.

**Contract (Docstring):** Compose the transform from the entity's enclosing body down through any nested
MJCF `<frame>` wrappers to the entity's own local frame.

MJCF `<frame>` elements add an extra coordinate system between a body
and its children without creating a new body. `mujoco.MjSpec` preserves
them: `geom.frame` / `body.frame` is the immediate parent frame (or
`None`), and `geom.pos` / `body.pos` are expressed relative to that
frame. The returned matrix is therefore `body_T_leafFrame` (identity if
the entity is not inside any frame).

MuJoCo folds frames into their children while compiling, so this composition is
only needed because the parser reads the editable `MjSpec` rather than the
compiled `MjModel`.

**Parameters:**
- `entity`: `mujoco.MjsBody | mujoco.MjsGeom`

**Returns:** `HomogeneousTransformationMatrix`

**Implementation Details:**
- Key calls: `reversed`, `numpy.asarray`, `numpy.linalg.norm`, `HomogeneousTransformationMatrix.from_xyz_quaternion`, `HomogeneousTransformationMatrix`, `chain.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py:423 (MJCFParser.parse_joints)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py:492 (MJCFParser.parse_geom)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py:639 (MJCFParser.parse_joint)`

#### `MJCFParser._apply_geoms_to_body`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py:L276-L331`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py#L276-L331) (56 LOC)

```python
def _apply_geoms_to_body(self, mujoco_body: mujoco.MjsBody, body: Body) -> None
```

**Explanation:** Converts every `mujoco.MjsGeom` on `mujoco_body` into a `Shape` via `parse_geom` and attaches `ContactParameters` (friction, stiffness `solref`, impedance `solimp`) and `MujocoGeom` (`contype`, `conaffinity`) simulator properties. It partitions shapes into visual (by `GeomVisibilityAndCollisionType` group) and collision (`contype != 0 or conaffinity != 0`) collections, optionally falling back to contact-excluded shapes when `use_visual_as_collision_backup` is enabled.

**Contract (Docstring):** Parse geoms of a Mujoco body and attach them as visual/collision shapes to a
Body.

A body counts as having no collision geometry when every one of its geoms is
excluded from contact through `contype=0` and `conaffinity=0`, which is when
`use_visual_as_collision_backup` lets those geoms collide instead.

**Parameters:**
- `mujoco_body`: `mujoco.MjsBody` — The Mujoco body whose geoms to parse.
- `body`: `Body` — The semdt Body to attach the shapes to.

**Returns:** `None`

**Implementation Details:**
- Key calls: `ShapeCollection`, `self.parse_geom`, `shape.add_simulator_property`, `ContactParameters`, `MujocoContactDimensionality(mujoco_geom.condim).acting_friction`, `MujocoContactDimensionality`, `ContactFriction`, `mujoco_geom.friction.tolist`, `ContactStiffness`, `timedelta` (+7 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py:202 (MJCFParser.create_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py:340 (MJCFParser.parse_body)`

#### `MJCFParser.parse_body`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py:L333-L349`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py#L333-L349) (17 LOC)

```python
def parse_body(self, mujoco_body: mujoco.MjsBody)
```

**Explanation:** Parse a Mujoco body and add it to the world.

**Parameters:**
- `mujoco_body`: `mujoco.MjsBody` — The Mujoco body to parse.

**Implementation Details:**
- Recursive implementation.
- Key calls: `self.parse_body`, `self.world.add_kinematic_structure_entity`, `body.add_simulator_property`, `MujocoBody`, `GravityCompensation`, `float`, `self.parse_inertial`, `self._apply_geoms_to_body`, `Body`, `PrefixedName`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py:205 (MJCFParser.create_world)`

#### `MJCFParser.parse_inertial`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py:L351-L393`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py#L351-L393) (43 LOC)

```python
def parse_inertial(self, mujoco_body: mujoco.MjsBody) -> Inertial | None
```

**Explanation:** Extracts mass, center of mass (`ipos`), and inertia tensor from a `mujoco.MjsBody`, returning `None` when mass is near zero or `ipos` contains `NaN`. If `fullinertia` is specified it builds `InertiaTensor.from_values` directly; otherwise it combines diagonal `inertia` principal moments with the quaternion-derived `PrincipalAxes` rotation matrix (`iquat`, scalar-first).

**Contract (Docstring):** Parse the inertial properties of a Mujoco body.

**Parameters:**
- `mujoco_body`: `mujoco.MjsBody` — The Mujoco body to parse.

**Returns:** `Inertial | None` — The Inertial properties of the body, or None if not applicable.

**Implementation Details:**
- Key calls: `Inertial`, `Point3.from_iterable`, `numpy.isnan(full_inertia).any`, `numpy.isnan`, `InertiaTensor.from_values`, `PrincipalMoments.from_values`, `PrincipalAxes.from_rotation_matrix`, `RotationMatrix`, `Rotation.from_quat(mujoco_body.iquat, scalar_first=True).as_matrix`, `Rotation.from_quat` (+3 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py:341 (MJCFParser.parse_body)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_urdf.py:317 (test_inertia_tensor_is_expressed_in_the_link_frame)`

#### `MJCFParser.parse_joints`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py:L395-L437`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py#L395-L437) (43 LOC)

```python
def parse_joints(self, mujoco_body: mujoco.MjsBody)
```

**Explanation:** Creates kinematic connections for a `mujoco.MjsBody` by delegating each entry in `mujoco_body.joints` to `parse_joint`. When a body has zero joints, it composes `_compose_frame_chain(mujoco_body)` with the body's local position/normalized quaternion and adds a `FixedConnection` between the parent and child bodies.

**Contract (Docstring):** Parse the joints of a Mujoco body and add them to the world.

**Parameters:**
- `mujoco_body`: `mujoco.MjsBody` — The Mujoco body whose joints to parse.

**Implementation Details:**
- Key calls: `len`, `numpy.linalg.norm`, `HomogeneousTransformationMatrix.from_xyz_quaternion`, `self._compose_frame_chain`, `self.world.get_kinematic_structure_entity_by_name`, `self.world.add_connection`, `FixedConnection`, `self.parse_joint`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py:208 (MJCFParser.create_world)`

#### `MJCFParser._resolve_primitive_texture`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py:L439-L470`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py#L439-L470) (32 LOC)

```python
def _resolve_primitive_texture(self, mujoco_geom: mujoco.MjsGeom) -> Texture | None
```

**Explanation:** Resolves an optional `Texture` for primitive MJCF geoms (plane, box, sphere, cylinder) by looking up `mujoco_geom.material`, its RGB texture entry (`material.textures[1]`), and the corresponding `MjsTexture` in `self.spec`. If the texture file exists under `self.spec.texturedir`, it returns a `Texture` preserving `texrepeat` and `texuniform`; otherwise it returns `None`.

**Contract (Docstring):** Resolves the texture a primitive (box/sphere/cylinder/plane) geom's `material`
references, if any. Mesh geoms resolve their texture separately, as part of
their own trimesh visual (see the `mjGEOM_MESH` case in `parse_geom`).

**Parameters:**
- `mujoco_geom`: `mujoco.MjsGeom` — The Mujoco geometry whose material to resolve a texture from.

**Returns:** `Texture | None` — The resolved texture, or `None` if the geom has no material, its material has no texture, or the texture file cannot be found on disk.

**Implementation Details:**
- Key calls: `Texture`, `tuple`, `mujoco_material.texrepeat.tolist`, `bool`, `os.path.isfile`, `os.path.join`, `os.path.dirname`, `self.spec.texture`, `self.spec.material`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py:527 (MJCFParser.parse_geom)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py:519 (MJCFParser.parse_geom)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py:512 (MJCFParser.parse_geom)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py:505 (MJCFParser.parse_geom)`

#### `MJCFParser.parse_geom`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py:L472-L602`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py#L472-L602) (131 LOC)

```python
def parse_geom(self, mujoco_geom: mujoco.MjsGeom) -> Shape
```

**Explanation:** Converts a `mujoco.MjsGeom` into a `Shape` positioned at `_compose_frame_chain(mujoco_geom) @ frame_to_geom_transform`, replacing near-zero sizes with `100.0` to approximate infinite planes. It maps planes and boxes to `Box`, spheres to `Sphere`, cylinders to `Cylinder`, ellipsoids to scaled `trimesh` icosphere `Mesh`es, and mesh geoms to file-backed `Mesh`es with resolved textures and scale, raising `NotImplementedError` for unsupported geom types.

**Contract (Docstring):** Parse a Mujoco geometry and convert it into a Shape object.

**Parameters:**
- `mujoco_geom`: `mujoco.MjsGeom` — The Mujoco geometry to parse.

**Returns:** `Shape` — The Shape object representing the geometry.

**Implementation Details:**
- Key calls: `NotImplementedError`, `Box`, `Scale`, `self._resolve_primitive_texture`, `Sphere`, `Cylinder`, `trimesh.creation.icosphere`, `unit_sphere.apply_scale`, `Mesh.from_trimesh`, `self.spec.mesh` (+15 more)
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py:292 (MJCFParser._apply_geoms_to_body)`

#### `MJCFParser.parse_joint`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py:L604-L708`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py#L604-L708) (105 LOC)

```python
def parse_joint(self, parent_name: str, child_name: str, mujoco_joint: mujoco.MjsJoint | None=None)
```

**Explanation:** Translates a `mujoco.MjsJoint` (or `None` for a `FixedConnection`) into a `World` connection between `parent_name` and `child_name`. It computes `parent_T_joint` through the child body's frame chain and joint offset, creates a `Connection6DoF` for `mjJNT_FREE`, or builds a 1-DoF connection with normalized screw axis, `parse_dof`, `JointDynamics`, and a `MujocoJoint` simulator property (handling MuJoCo `< 3.7` vs `>= 3.7` scalar/array damping and stiffness).

**Contract (Docstring):** Parse a Mujoco joint and add it to the world.

**Parameters:**
- `parent_name`: `str` — The name of the parent body.
- `child_name`: `str` — The name of the child body.
- `mujoco_joint`: `mujoco.MjsJoint | None` = `None` — The Mujoco joint to parse. If None, a fixed connection is created.

**Implementation Details:**
- Key calls: `self.world.add_connection`, `FixedConnection`, `self.spec.body`, `numpy.linalg.norm`, `HomogeneousTransformationMatrix.from_xyz_quaternion`, `self._compose_frame_chain`, `Connection6DoF.create_with_dofs`, `child_body_to_joint_transform.inverse`, `Vector3`, `joint_axis.scale` (+13 more)
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py:402 (MJCFParser.parse_joints)`

#### `MJCFParser.parse_dof`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py:L710-L742`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py#L710-L742) (33 LOC)

```python
def parse_dof(self, mujoco_joint: mujoco.MjsJoint) -> DegreeOfFreedom
```

**Explanation:** Returns an existing `DegreeOfFreedom` for `mujoco_joint.name` or creates and registers a new one in `self.world`, redirecting mimic joints via `self.mimic_joints`. When `mujoco_joint.range` is non-zero, it attaches `DegreeOfFreedomLimits.from_position_range_and_speed` using `self.default_joint_velocity_limit` since MJCF joints do not specify velocity limits.

**Contract (Docstring):** Parse a Mujoco joint and return the corresponding DegreeOfFreedom.

**Parameters:**
- `mujoco_joint`: `mujoco.MjsJoint` — The Mujoco joint to parse.

**Returns:** `DegreeOfFreedom` — The DegreeOfFreedom corresponding to the joint.

**Implementation Details:**
- Key calls: `self.world.get_degree_of_freedom_by_name`, `DegreeOfFreedom`, `PrefixedName`, `DegreeOfFreedomLimits.from_position_range_and_speed`, `float`, `self.world.add_degree_of_freedom`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py:666 (MJCFParser.parse_joint)`

#### `MJCFParser.parse_actuator`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py:L744-L788`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py#L744-L788) (45 LOC)

```python
def parse_actuator(self, mujoco_actuator: mujoco.MjsActuator)
```

**Explanation:** Parses a `mujoco.MjsActuator` with joint (`mjTRN_JOINT`) or tendon (`mjTRN_TENDON`) transmission into a `World` `Actuator`, skipping unsupported transmission types with a warning. It binds the actuator to the single-DoF joint's or tendon's `DegreeOfFreedom` and attaches a `MujocoActuator` simulator property capturing activation, control, force, bias, dynamics, and gain parameters.

**Contract (Docstring):** Parse a Mujoco actuator and add it to the world.

**Parameters:**
- `mujoco_actuator`: `mujoco.MjsActuator` — The Mujoco actuator to parse.

**Implementation Details:**
- Key calls: `self.world.add_actuator`, `actuator.add_simulator_property`, `MujocoActuator`, `self.world.get_connection_by_name`, `list`, `len`, `actuator.add_dof`, `self.world.get_degree_of_freedom_by_name`, `Actuator`, `PrefixedName` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py:217 (MJCFParser.create_world)`

#### `MJCFParser.parse_camera`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py:L790-L856`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py#L790-L856) (67 LOC)

```python
def parse_camera(self, mujoco_camera: mujoco.MjsCamera)
```

**Explanation:** Parses a `mujoco.MjsCamera` into a `MujocoCamera` simulator property attached to its parent `Body`. It sanitizes `NaN` arrays (defaulting resolution to `[1, 1]`, intrinsics and position to zeros, quaternion to `[1, 0, 0, 0]`) and guards the `orthographic` flag for MuJoCo versions prior to `3.5.0`.

**Parameters:**
- `mujoco_camera`: `mujoco.MjsCamera`

**Implementation Details:**
- Key calls: `body.add_simulator_property`, `MujocoCamera`, `mujoco.mj_version`, `self.world.get_body_by_name`, `numpy.isnan(mujoco_camera.quat).any`, `numpy.isnan`, `mujoco_camera.quat.tolist`, `numpy.isnan(mujoco_camera.pos).any`, `mujoco_camera.pos.tolist`, `numpy.isnan(mujoco_camera.sensor_size).any` (+13 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py:211 (MJCFParser.create_world)`

#### `MJCFParser.parse_light`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py:L858-L885`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py#L858-L885) (28 LOC)

```python
def parse_light(self, mujoco_light: mujoco.MjsLight)
```

**Explanation:** Parses a `mujoco.MjsLight` into a `MujocoLight` simulator property attached to its parent `Body`, copying mode, directional flag, active/shadow booleans, position, direction, Phong color components (`ambient`, `diffuse`, `specular`), attenuation, cutoff, exponent, and bulb radius.

**Contract (Docstring):** Parse a Mujoco light and attach it to its parent body.

**Parameters:**
- `mujoco_light`: `mujoco.MjsLight` — The Mujoco light to parse.

**Implementation Details:**
- Key calls: `body.add_simulator_property`, `MujocoLight`, `bool`, `mujoco_light.pos.tolist`, `mujoco_light.dir.tolist`, `mujoco_light.ambient.tolist`, `mujoco_light.diffuse.tolist`, `mujoco_light.specular.tolist`, `mujoco_light.attenuation.tolist`, `self.world.get_body_by_name`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py:214 (MJCFParser.create_world)`

#### `MJCFParser.parse_equalities`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py:L887-L917`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py#L887-L917) (31 LOC)

```python
def parse_equalities(self)
```

**Explanation:** Iterates over `self.spec.equalities` to record joint-mimic mappings (`mjEQ_JOINT`) in `self.mimic_joints` and attach `MujocoEquality` world simulator properties for body welds (`mjEQ_WELD`) and point connects (`mjEQ_CONNECT`). Unsupported equality types are skipped with a warning log.

**Implementation Details:**
- Mutates state: `self.mimic_joints`
- Key calls: `self.world.add_simulator_property`, `MujocoEquality`, `equality.data.tolist`, `logger.warning`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py:197 (MJCFParser.create_world)`

#### `MJCFParser.parse_tendons`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py:L919-L967`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py#L919-L967) (49 LOC)

```python
def parse_tendons(self) -> None
```

**Explanation:** Creates a `DegreeOfFreedom` and a `MujocoTendon` world simulator property for each tendon in `self.spec.tendons`. It queries `self.resolved_document` XPath for `<tendon><fixed>` joint coupling coefficients and preserves damping, stiffness (version-aware for MuJoCo `< 3.7`), solver parameters, spring length, and visual attributes.

**Contract (Docstring):** Add a degree of freedom for every tendon of the scene, carrying the tendon's
MuJoCo properties and the coefficient of every joint a fixed tendon couples.

**Returns:** `None`

**Implementation Details:**
- Key calls: `joint.get`, `float`, `self.resolved_document.findall`, `DegreeOfFreedom`, `PrefixedName`, `self.world.add_degree_of_freedom`, `self.world.add_simulator_property`, `MujocoTendon`, `tendon.actfrcrange.tolist`, `mujoco.mj_version` (+9 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py:198 (MJCFParser.create_world)`
