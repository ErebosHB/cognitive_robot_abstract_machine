[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.adapters.gazebo`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py) (1109 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 8 classes, 0 top-level functions, 46 total functions/methods (46 active, 0 test-only, 0 unreferenced)

## Overview

Implements `GazeboParser`, `SdfJointType`, and SDF parsing exceptions to load Gazebo SDF world and model files (including `model.config` resolution, `<include>` wrappers, inertials, primitives/meshes, joints, and limits) into `World` instances.

> **Module docstring:** A parser of Gazebo SDF files into worlds, and the errors it raises.

## Contents

- **Classes:** [`SdfJointType`](#class-sdfjointtype) (2 methods), [`GazeboParser`](#class-gazeboparser) (32 methods), [`MissingRootElement`](#class-missingrootelement) (2 methods), [`MalformedPose`](#class-malformedpose) (2 methods), [`UnsupportedJointType`](#class-unsupportedjointtype) (2 methods), [`UnsupportedGeometryType`](#class-unsupportedgeometrytype) (2 methods), [`UnsupportedPoseReference`](#class-unsupportedposereference) (2 methods), [`UnsupportedAxisReference`](#class-unsupportedaxisreference) (2 methods)

## Classes

### Class `SdfJointType`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:L74-L103`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py#L74-L103) | **Bases:** `StrEnum` | **Class references:** 5 prod, 0 test

The SDF joint types this parser builds a connection for.

#### `SdfJointType.connection_specification_type`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:L85-L94`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py#L85-L94) (10 LOC)

```python
@property
def connection_specification_type(self) -> type[ConnectionSpecification]
```

**Explanation:** Read-only property returning `{SdfJointType.REVOLUTE: ScrewAxisConnectionSpecification, SdfJointType.CONTINUOUS: ScrewAxisConnectionSpecification, SdfJointType.PRISMATIC: ScrewAxisConnectionSpecification, SdfJo`.

**Returns:** `type[ConnectionSpecification]` — The specification of the connection this joint type becomes.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:759 (GazeboParser.parse_joint)`

#### `SdfJointType.create_screw_axis`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:L96-L103`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py#L96-L103) (8 LOC)

```python
def create_screw_axis(self, *, direction: Vector3) -> ScrewAxis
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `direction`: `Vector3` — The unit vector this movable joint moves along or about.

**Returns:** `ScrewAxis` — The screw axis of the connection this movable joint type becomes.

**Implementation Details:**
- Key calls: `ScrewAxisConnection.create_revolute_screw_axis`, `ScrewAxisConnection.create_prismatic_screw_axis`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:774 (GazeboParser.parse_joint)`

### Class `GazeboParser`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:L107-L963`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py#L107-L963) | **Bases:** `WorldModelParser` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 38 test

Parses Gazebo SDF model and world descriptions into worlds.

Files of SDF 1.4 through 1.8 are accepted: both the pre-1.7 `frame` and the
post-1.7 `relative_to` pose syntax are read, and both are only supported with
default frame semantics. Constructs outside the supported subset, such as named
frame references, axes expressed in another frame, and joint or geometry types
without a counterpart, raise a `ParsingError` subclass naming the construct.
The declared version is never branched on.

> **Note:** A model declared `static` is attached rigidly, but joints inside it stay
    movable.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `sdf` | `str` | *(required)* | The SDF document. |
| `prefix` | `str \| None` | `None` | The prefix for every name used in this world. |
| `path_resolver` | `PathResolver` | `field(default_factory=CompositePathResolver)` | The path resolver used for the URIs referenced by this document. |
| `model_element_cache` | `dict` | `field(default_factory=dict)` | Maps a model description file path to its already parsed `model` element, so that a world instantiating the same model many times parses its file only once. |

#### `GazeboParser.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:L143-L144`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py#L143-L144) (2 LOC)

```python
def __post_init__(self)
```

**Explanation:** Parses the raw SDF XML string `self.sdf` with `ElementTree.fromstring` during dataclass initialization and stores the resulting root XML element in `self.root_element` for subsequent world and model traversal.

**Implementation Details:**
- Mutates state: `self.root_element`
- Key calls: `ElementTree.fromstring`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `GazeboParser.world_link_name`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:L147-L152`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py#L147-L152) (6 LOC)

```python
@classproperty
def world_link_name(cls) -> str
```

**Explanation:** Class-level property returning `'world'`.

**Returns:** `str` — The reserved link name that refers to the simulation world rather than a model link.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:575 (GazeboParser.is_attached_to_a_link)`

#### `GazeboParser.truthy_values`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:L155-L159`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py#L155-L159) (5 LOC)

```python
@classproperty
def truthy_values(cls) -> tuple[str, ...]
```

**Explanation:** Class-level property returning `('1', 'true')`.

**Returns:** `tuple[str, ...]` — The texts that SDF accepts for a boolean element that is set.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:812 (GazeboParser.parse_axis)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:938 (GazeboParser.parse_boolean)`

#### `GazeboParser.interpreted_elements`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:L162-L167`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py#L162-L167) (6 LOC)

```python
@classproperty
def interpreted_elements(cls) -> tuple[str, ...]
```

**Explanation:** Class-level property returning `('model', 'include', 'link', 'joint', 'pose', 'static')`.

**Returns:** `tuple[str, ...]` — The child elements of a world or model that carry into the parsed world.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:312 (GazeboParser.attach_contained_models)`

#### `GazeboParser.from_file`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:L172-L197`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py#L172-L197) (26 LOC)

```python
@classmethod
def from_file(cls, file_path: str, prefix: str | None=None, path_resolver: PathResolver | None=None) -> GazeboParser
```

**Explanation:** Constructs a `GazeboParser` from an SDF file path by resolving `file_path` through the given `path_resolver` (or a default `CompositePathResolver`), reading the XML text, and initializing the parser with the optional `prefix`. When no `path_resolver` is supplied, it attaches `resolver_for_file(resolved_path)` so `model://` URIs and relative assets resolve automatically next to the SDF file.

**Contract (Docstring):** Creates a parser for a description file.

Unless a resolver is given, one is built that finds `model://` URIs relative
to the file, so that a world shipped next to its models parses without further
configuration.

**Parameters:**
- `file_path`: `str` — The path of the file to parse.
- `prefix`: `str | None` = `None` — The prefix for every name used in this world.
- `path_resolver`: `PathResolver | None` = `None` — The resolver for the URIs referenced by the file.

**Returns:** `GazeboParser` — A parser for the described world.

**Implementation Details:**
- Key calls: `cls`, `open`, `file.read`, `cls.resolver_for_file`, `file_locator.resolve`, `CompositePathResolver`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 36)
- Overrides: `semantic_digital_twin.world_source.WorldModelParser.from_file`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/specifications/worlds.py:143 (WorldSpecification.from_gazebo)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_gazebo.py:170 (TestModelFileSelection.test_prefers_highest_declared_version)`, `test/semantic_digital_twin_test/test_adapters/test_gazebo.py:177 (TestModelFileSelection.test_reports_directory_without_configuration)`, `test/semantic_digital_twin_test/test_adapters/test_gazebo.py:191 (TestSingleModelParsing.test_body_is_named_after_model_and_link)`, `test/semantic_digital_twin_test/test_adapters/test_gazebo.py:198 (TestSingleModelParsing.test_parses_every_visual_shape)`, `test/semantic_digital_twin_test/test_adapters/test_gazebo.py:203 (TestSingleModelParsing.test_parses_shape_dimensions)` (+31 more)

#### `GazeboParser.resolver_for_file`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:L200-L230`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py#L200-L230) (31 LOC)

```python
@staticmethod
def resolver_for_file(file_path: str) -> CompositePathResolver
```

**Explanation:** Creates a `CompositePathResolver` configured for standard Gazebo world layouts relative to `file_path`. It inspects the file's directory plus up to two parent levels, chaining a `ModelUriResolver` for `<root>/models` directories, a `SearchPathFileResolver` over those root directories, a `FileUriResolver` anchored at the file's directory, and a `PackageUriResolver` for ROS package URIs.

**Contract (Docstring):** Builds a resolver that searches for models and assets in the usual places
relative to a description file, covering both flat and nested world directory
layouts.

Models are looked up in a `models` directory at or above the file, and the
directories holding those are also searched for the relative paths that
descriptions written for a resource search path use.

**Parameters:**
- `file_path`: `str` — The path of the file whose location is used for the search.

**Returns:** `CompositePathResolver` — The resolver for the URIs referenced by that file.

**Implementation Details:**
- Key calls: `CompositePathResolver`, `ModelUriResolver`, `os.path.join`, `SearchPathFileResolver`, `FileUriResolver`, `PackageUriResolver`, `os.path.normpath`, `os.path.dirname`, `os.path.abspath`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:192 (GazeboParser.from_file)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_gazebo.py:155 (TestModelUriResolution.test_inferred_from_world_file_location)`

#### `GazeboParser.create_world`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:L234-L253`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py#L234-L253) (20 LOC)

```python
def create_world(self) -> World
```

**Explanation:** Differs from
`semantic_digital_twin.world_source.WorldSource.create_world` in what
is created from a document without a `world` element.

**Returns:** `World` — The world described by a `world` element, or by a single `model` element if the document describes one model.

**Implementation Details:**
- Key calls: `self.parse_model`, `model_element.get`, `MissingRootElement`, `self.root_element.find`, `self.parse_world`, `logger.debug`, `self.root_element.get`
- Raises: `MissingRootElement`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.world_source.WorldSource.create_world) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 34)
- Overrides: `semantic_digital_twin.world_source.WorldSource.create_world`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_gazebo.py:191 (TestSingleModelParsing.test_body_is_named_after_model_and_link)`, `test/semantic_digital_twin_test/test_adapters/test_gazebo.py:198 (TestSingleModelParsing.test_parses_every_visual_shape)`, `test/semantic_digital_twin_test/test_adapters/test_gazebo.py:203 (TestSingleModelParsing.test_parses_shape_dimensions)`, `test/semantic_digital_twin_test/test_adapters/test_gazebo.py:211 (TestSingleModelParsing.test_parses_shape_origin)`, `test/semantic_digital_twin_test/test_adapters/test_gazebo.py:216 (TestSingleModelParsing.test_parses_material_color)` (+29 more)

#### `GazeboParser.parse_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:L257-L272`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py#L257-L272) (16 LOC)

```python
def parse_world(self, element: ElementTree.Element) -> World
```

**Explanation:** Parses a `world` element into a world with an explicit root body that all
contained models are attached to.

**Parameters:**
- `element`: `ElementTree.Element` — The `world` element to parse.

**Returns:** `World` — The world holding every model the element contains.

**Implementation Details:**
- Key calls: `self.attach_contained_models`, `world.modify_world`, `world.add_kinematic_structure_entity`, `Body`, `PrefixedName`, `World`, `element.get`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:247 (GazeboParser.create_world)`

#### `GazeboParser.attach_contained_models`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:L274-L314`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py#L274-L314) (41 LOC)

```python
def attach_contained_models(self, world: World, container: ElementTree.Element) -> None
```

**Explanation:** Attaches all `<include>` and inline `<model>` children of an SDF `container` (`<world>` or `<model>`) to `world`. It handles Gazebo's non-canonical pattern of wrapping an `<include>` inside a `<model>` element by forwarding the wrapper's instance name and pose to `attach_included_model`, parses inline models via `parse_model` and `merge_at_pose`, and logs debug messages for any unrecognized XML tags not in `self.interpreted_elements`.

**Contract (Docstring):** Attaches every model the container references to the root of the world, whether
it is included by URI or written inline.

Gazebo's non-canonical idiom of wrapping an `include` in a `model` element
is supported alongside the canonical form; the wrapper supplies the instance
name and a pose that composes with the pose of the include.

**Parameters:**
- `world`: `World` — The world the models are attached to.
- `container`: `ElementTree.Element` — The `world` or `model` element holding the references.

**Returns:** `None`

**Implementation Details:**
- Key calls: `logger.debug`, `container.findall`, `model_element.get`, `model_element.find`, `self.attach_included_model`, `self.parse_pose`, `self.parse_model`, `self.merge_at_pose`, `self.parse_boolean`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:271 (GazeboParser.parse_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:508 (GazeboParser.parse_model)`

#### `GazeboParser.attach_included_model`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:L316-L350`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py#L316-L350) (35 LOC)

```python
def attach_included_model(self, world: World, include_element: ElementTree.Element, instance_name: str | None, wrapper_pose: HomogeneousTransformationMatrix | None=None) -> None
```

**Explanation:** Resolves an SDF `<include>` element's `<uri>` via `load_model_element`, determines the instance name (preferring `<include>/<name>`, then `instance_name`, then the model's `name` attribute), and composes the include pose with an optional `wrapper_pose`. It inherits `<static>` from either the `<include>` or the referenced `<model>`, parses the model into a sub-world with `parse_model`, and merges it into `world` via `merge_at_pose`.

**Contract (Docstring):** Resolves an `include` to its model file and attaches an instance of it.

**Parameters:**
- `world`: `World` — The world the instance is attached to.
- `include_element`: `ElementTree.Element` — The `include` element to resolve.
- `instance_name`: `str | None` — The name of the instance, taken from a wrapping `model` element if there is one.
- `wrapper_pose`: `HomogeneousTransformationMatrix | None` = `None` — The pose of the wrapping `model` element, which the pose of the include is expressed in.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.merge_at_pose`, `self.parse_boolean`, `self.parse_model`, `name.strip`, `model_element.find`, `include_element.find`, `self.parse_pose`, `include_element.findtext`, `model_element.get`, `self.load_model_element` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:289 (GazeboParser.attach_contained_models)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:295 (GazeboParser.attach_contained_models)`

#### `GazeboParser.merge_at_pose`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:L352-L380`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py#L352-L380) (29 LOC)

```python
def merge_at_pose(self, world: World, sub_world: World, pose: HomogeneousTransformationMatrix, is_static: bool) -> None
```

**Explanation:** Merges a parsed model `sub_world` into `world` at `pose` relative to `world.root`. Dynamic models (`is_static=False`) are merged with `world.merge_world_at_pose` so they retain 6-DoF freedom, whereas static models are rigidly attached via a `FixedConnection` between `world.root` and `sub_world.root` passed to `world.merge_world`.

**Contract (Docstring):** Merges a model into the world at a pose relative to the world root.

A static model is attached rigidly, so that it does not gain the degrees of
freedom a free-floating model would.

**Parameters:**
- `world`: `World` — The world the model is merged into.
- `sub_world`: `World` — The world holding the model.
- `pose`: `HomogeneousTransformationMatrix` — The pose of the model relative to the root of the world.
- `is_static`: `bool` — Whether the model is declared static.

**Returns:** `None`

**Implementation Details:**
- Key calls: `world.merge_world`, `FixedConnection`, `PrefixedName`, `world.merge_world_at_pose`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:304 (GazeboParser.attach_contained_models)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:350 (GazeboParser.attach_included_model)`

#### `GazeboParser.load_model_element`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:L384-L405`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py#L384-L405) (22 LOC)

```python
def load_model_element(self, uri: str) -> ElementTree.Element
```

**Explanation:** Loads the `model` element a `model://` URI refers to.

Documents are cached, because a world typically instantiates the same model many
times.

**Parameters:**
- `uri`: `str` — The URI of the model directory.

**Returns:** `ElementTree.Element` — The `model` element of the model's description file.

**Implementation Details:**
- Key calls: `MissingRootElement`, `root_element.find`, `ElementTree.parse(model_file).getroot`, `ElementTree.parse`, `self.model_file_of_directory`, `self.path_resolver.resolve`
- Raises: `MissingRootElement`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:334 (GazeboParser.attach_included_model)`

#### `GazeboParser.model_file_of_directory`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:L407-L438`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py#L407-L438) (32 LOC)

```python
def model_file_of_directory(self, model_directory: str) -> str
```

**Explanation:** Locates a Gazebo model's SDF file by reading `model.config` inside `model_directory` and iterating over its `<sdf>` entries. It raises `PathResolutionError` if `model.config` is missing or declares no `<sdf>` tags, and otherwise selects the highest-versioned entry using `version_of` (breaking ties in favor of filenames without hyphens) and returns its joined path.

**Contract (Docstring):** Reads the `model.config` of a model directory and returns the description file
it points at, preferring the highest declared version.

The version only selects between the files a model ships; whether the parser
supports the file's contents is decided per construct while parsing.

**Parameters:**
- `model_directory`: `str` — The directory holding the model.

**Returns:** `str` — The path of the model's description file.

**Implementation Details:**
- Key calls: `os.path.join`, `max`, `PathResolutionError`, `self.version_of`, `sdf_element.get`, `os.path.basename`, `sdf_element.text.strip`, `ElementTree.parse(config_path).getroot().iter`, `ElementTree.parse(config_path).getroot`, `ElementTree.parse` (+1 more)
- Raises: `PathResolutionError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:395 (GazeboParser.load_model_element)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_gazebo.py:171 (TestModelFileSelection.test_prefers_highest_declared_version)`, `test/semantic_digital_twin_test/test_adapters/test_gazebo.py:179 (TestModelFileSelection.test_reports_directory_without_configuration)`

#### `GazeboParser.version_of`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:L441-L446`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py#L441-L446) (6 LOC)

```python
@staticmethod
def version_of(version: str) -> tuple[int, ...]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `version`: `str` — A dotted version such as `1.6`.

**Returns:** `tuple[int, ...]` — The version as a tuple that orders like the version does.

**Implementation Details:**
- Key calls: `tuple`, `int`, `version.split`, `part.isdigit`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:426 (GazeboParser.model_file_of_directory)`

#### `GazeboParser.parse_model`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:L450-L509`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py#L450-L509) (60 LOC)

```python
def parse_model(self, element: ElementTree.Element, instance_name: str) -> World
```

**Explanation:** Converts an SDF `<model>` element into a standalone `World` named `instance_name` by parsing all `<link>` elements and their model-frame poses, filtering `<joint>` elements attached to links, and building `ConnectionSpecificationWithEndpoints` via `parse_joint`. Inside `world.modify_world()`, it selects a root body via `root_body_of`, connects all joints, attaches any unjointed links to the root via `attach_unjointed_link` using `model_T_root.inverse() @ model_T_link`, and finally recurses into nested models with `attach_contained_models`.

**Contract (Docstring):** Parses a `model` element into a world of its own, whose root is the model's
root link.

Link poses in SDF are relative to the model rather than to the parent link, so
the kinematic tree is reconstructed from the joints.

**Parameters:**
- `element`: `ElementTree.Element` — The `model` element to parse.
- `instance_name`: `str` — The name that prefixes every name in the model, which distinguishes several instances of the same model.

**Returns:** `World` — The world holding the model.

**Implementation Details:**
- Key calls: `self.attach_contained_models`, `world.modify_world`, `world.add_kinematic_structure_entity`, `connection_specification_with_endpoints.connect`, `bodies.items`, `self.attach_unjointed_link`, `model_T_root.inverse`, `self.root_body_of`, `World`, `self.parse_joint` (+10 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:253 (GazeboParser.create_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:303 (GazeboParser.attach_contained_models)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:349 (GazeboParser.attach_included_model)`

#### `GazeboParser.root_body_of`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:L512-L526`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py#L512-L526) (15 LOC)

```python
@staticmethod
def root_body_of(bodies: dict[str, Body], child_link_names: set, instance_name: str) -> Body
```

**Explanation:** Determines the root link of a model, which is the first link no joint moves.

**Parameters:**
- `bodies`: `dict[str, Body]` — The bodies of the model, by link name.
- `child_link_names`: `set` — The names of the links that are the child of a joint.
- `instance_name`: `str` — The name of the model instance, used when it has no links.

**Returns:** `Body` — The body that roots the model.

**Implementation Details:**
- Key calls: `Body`, `PrefixedName`, `bodies.items`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:487 (GazeboParser.parse_model)`

#### `GazeboParser.attach_unjointed_link`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:L528-L563`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py#L528-L563) (36 LOC)

```python
def attach_unjointed_link(self, world: World, root_body: Body, body: Body, root_T_link: HomogeneousTransformationMatrix, is_static: bool) -> None
```

**Explanation:** Connects a link body that has no defining SDF joint to the model's `root_body` at `root_T_link`. If `is_static` is true, it adds a `FixedConnection`; otherwise it creates a free-floating `Connection6DoF` via `Connection6DoF.create_with_dofs`, adds it to `world`, and sets its `origin` to `root_T_link`.

**Contract (Docstring):** Attaches a link that no joint connects to the root of its model.

Such a link is a free body, unless the model is static, in which case it is
fixed in place like the rest of the model.

**Parameters:**
- `world`: `World` — The world the link is added to.
- `root_body`: `Body` — The root of the model.
- `body`: `Body` — The body of the unjointed link.
- `root_T_link`: `HomogeneousTransformationMatrix` — The pose of the link relative to the root of the model.
- `is_static`: `bool` — Whether the model is declared static.

**Returns:** `None`

**Implementation Details:**
- Key calls: `world.add_connection`, `Connection6DoF.create_with_dofs`, `FixedConnection`, `PrefixedName`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:500 (GazeboParser.parse_model)`

#### `GazeboParser.is_attached_to_a_link`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:L565-L582`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py#L565-L582) (18 LOC)

```python
def is_attached_to_a_link(self, joint_element: ElementTree.Element) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `joint_element`: `ElementTree.Element` — The `joint` element to check.

**Returns:** `bool` — Whether both ends of the joint are links of the model rather than the simulation world.

**Implementation Details:**
- Key calls: `logger.debug`, `joint_element.get`, `joint_element.findtext('parent', '').strip`, `joint_element.findtext`, `joint_element.findtext('child', '').strip`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:473 (GazeboParser.parse_model)`

#### `GazeboParser.parse_link`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:L586-L601`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py#L586-L601) (16 LOC)

```python
def parse_link(self, element: ElementTree.Element, prefix: str) -> Body
```

**Explanation:** Parses a `link` element into a body with its shapes and inertial properties.

**Parameters:**
- `element`: `ElementTree.Element` — The `link` element to parse.
- `prefix`: `str` — The prefix of the name of the body.

**Returns:** `Body` — The body describing the link.

**Implementation Details:**
- Key calls: `self.parse_inertial`, `element.find`, `self.parse_shapes`, `element.findall`, `Body`, `PrefixedName`, `element.get`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:467 (GazeboParser.parse_model)`

#### `GazeboParser.parse_inertial`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:L603-L637`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py#L603-L637) (35 LOC)

```python
def parse_inertial(self, element: ElementTree.Element | None, body: Body) -> Inertial | None
```

**Explanation:** Parses an SDF `<inertial>` element into an `Inertial` dataclass expressed in the link frame of `body`, returning `None` if `element` is absent. It reads the inertial frame pose (`link_T_inertial`) and symmetric inertia components (`ixx`..`iyz`), rotates the inertia tensor into the link frame via similarity transform `R @ I @ R.T`, and returns `Inertial` with the parsed mass (default `1.0`) and center of mass `Point3`.

**Contract (Docstring):** Parses an `inertial` element.

SDF expresses the inertia tensor in the inertial frame of the link, so it is
rotated into the link frame, which is the frame `Inertial` expects.

**Parameters:**
- `element`: `ElementTree.Element | None` — The `inertial` element to parse.
- `body`: `Body` — The body the properties belong to, used as their reference frame.

**Returns:** `Inertial | None` — The inertial properties, or `None` if the link declares none.

**Implementation Details:**
- Key calls: `Inertial`, `self.parse_float`, `Point3`, `InertiaTensor`, `InertiaTensor.from_values`, `element.find`, `self.parse_pose(element.find('pose')).to_np`, `self.parse_pose`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:598 (GazeboParser.parse_link)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_urdf.py:317 (test_inertia_tensor_is_expressed_in_the_link_frame)`

#### `GazeboParser.parse_shapes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:L641-L660`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py#L641-L660) (20 LOC)

```python
def parse_shapes(self, elements: list[ElementTree.Element], body: Body) -> ShapeCollection
```

**Explanation:** Parses the `visual` or `collision` elements of a link.

**Parameters:**
- `elements`: `list[ElementTree.Element]` — The elements to parse.
- `body`: `Body` — The body the shapes belong to, used as their reference frame.

**Returns:** `ShapeCollection` — The shapes of the link.

**Implementation Details:**
- Key calls: `ShapeCollection`, `self.parse_geometry`, `element.find`, `self.parse_pose`, `self.parse_color`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:595 (GazeboParser.parse_link)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:596 (GazeboParser.parse_link)`

#### `GazeboParser.parse_geometry`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:L662-L712`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py#L662-L712) (51 LOC)

```python
def parse_geometry(self, element: ElementTree.Element, origin: HomogeneousTransformationMatrix, color: Color) -> Shape
```

**Explanation:** Translates an SDF `<geometry>` element into a concrete `Shape` (`Box`, `Sphere`, `Cylinder`, or `Mesh`) at `origin` with `color`. For `<mesh>`, it resolves the `<uri>` through `self.path_resolver` and applies any `<scale>` vector; for unsupported or empty geometry tags, it raises `UnsupportedGeometryType` listing the four supported primitives.

**Contract (Docstring):** Parses a `geometry` element into the shape it describes.

**Parameters:**
- `element`: `ElementTree.Element` — The `geometry` element to parse.
- `origin`: `HomogeneousTransformationMatrix` — The pose of the shape relative to its link.
- `color`: `Color` — The color of the shape.

**Returns:** `Shape` — The shape described by the element.

**Implementation Details:**
- Key calls: `UnsupportedGeometryType`, `mesh_element.findtext`, `Mesh`, `self.path_resolver.resolve`, `mesh_element.findtext('uri').strip`, `Scale`, `self.parse_vector`, `element.find`, `self.parse_float`, `Cylinder` (+3 more)
- Raises: `UnsupportedGeometryType`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:652 (GazeboParser.parse_shapes)`

#### `GazeboParser.parse_color`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:L714-L728`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py#L714-L728) (15 LOC)

```python
def parse_color(self, element: ElementTree.Element | None) -> Color
```

**Explanation:** Parses the diffuse color of a `material` element.

**Parameters:**
- `element`: `ElementTree.Element | None` — The `material` element to parse.

**Returns:** `Color` — The color of the material, white if it declares none.

**Implementation Details:**
- Key calls: `Color.from_rgba`, `float`, `diffuse.split`, `Color`, `element.findtext`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:655 (GazeboParser.parse_shapes)`

#### `GazeboParser.parse_joint`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:L732-L789`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py#L732-L789) (58 LOC)

```python
def parse_joint(self, element: ElementTree.Element, bodies: dict[str, Body], model_T_link: dict[str, HomogeneousTransformationMatrix]) -> ConnectionSpecificationWithEndpoints
```

**Explanation:** Parses an SDF `<joint>` element into a `ConnectionSpecificationWithEndpoints`, raising `UnsupportedJointType` if the `type` attribute is not in `SdfJointType`. Because SDF expresses joint poses in the child link frame (`child_T_connection`), it computes `parent_T_connection = model_T_link[parent].inverse() @ model_T_link[child] @ child_T_connection` and `connection_T_child = child_T_connection.inverse()`, populating screw axis, limits, and dynamics for 1-DoF active connection specifications.

**Contract (Docstring):** Parses a `joint` element into the specification of the joint it states.

The pose of an SDF joint is relative to its child link, so the connection is
placed at the joint and the child is offset back to its own frame.

**Parameters:**
- `element`: `ElementTree.Element` — The `joint` element to parse.
- `bodies`: `dict[str, Body]` — The bodies of the model, by link name.
- `model_T_link`: `dict[str, HomogeneousTransformationMatrix]` — The poses of the links relative to the model.

**Returns:** `ConnectionSpecificationWithEndpoints` — The specification of the joint.

**Implementation Details:**
- Key calls: `ConnectionSpecificationWithEndpoints`, `issubclass`, `specification_type`, `child_T_connection.inverse`, `joint_type.create_screw_axis`, `self.parse_axis`, `self.parse_limits`, `self.parse_dynamics`, `element.find`, `model_T_link[parent_name].inverse` (+8 more)
- Raises: `UnsupportedJointType` (If the joint type has no connection counterpart.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:481 (GazeboParser.parse_model)`

#### `GazeboParser.parse_axis`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:L791-L831`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py#L791-L831) (41 LOC)

```python
def parse_axis(self, element: ElementTree.Element, joint_name: str, parent_body: Body) -> Vector3
```

**Explanation:** Parses a joint's `<axis>` element into a unit-length `Vector3` in `parent_body`'s frame, defaulting to `(0, 0, 1)` when `<axis>` or `<xyz>` is omitted. It rejects non-default axis frames by raising `UnsupportedAxisReference` if `<use_parent_model_frame>` is truthy or `<xyz>` carries a non-empty `expressed_in` attribute, then normalizes the parsed vector with `axis.scale(a=1)`.

**Contract (Docstring):** Parses the axis of a `joint` element.

The axis is expressed in the frame of the joint, which is the frame the
connection places its motion in, so it is taken as it is written.

**Parameters:**
- `element`: `ElementTree.Element` — The `joint` element to parse.
- `joint_name`: `str` — The name of the joint, used to report an unsupported frame.
- `parent_body`: `Body` — The parent of the joint, used as the reference frame.

**Returns:** `Vector3` — The axis the joint moves along, scaled to unit length as SDF defines it.

**Implementation Details:**
- Key calls: `axis.scale`, `Vector3`, `self.parse_vector`, `UnsupportedAxisReference`, `xyz_element.get`, `axis_element.find`, `uses_model_frame.strip().lower`, `uses_model_frame.strip`, `axis_element.findtext`, `element.find`
- Raises: `UnsupportedAxisReference` (If the axis is expressed in another frame.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:775 (GazeboParser.parse_joint)`

#### `GazeboParser.parse_limits`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:L833-L866`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py#L833-L866) (34 LOC)

```python
def parse_limits(self, element: ElementTree.Element, joint_type: SdfJointType, joint_name: str) -> DegreeOfFreedomLimits
```

**Explanation:** Parses `<axis><limit>` into a `DegreeOfFreedomLimits` instance, returning unbounded limits when absent. It omits lower/upper position bounds for `SdfJointType.CONTINUOUS` joints, validates that any specified `velocity` limit is non-negative (raising `NegativeConnectionVelocity` otherwise), and constructs the limits via `DegreeOfFreedomLimits.from_position_range_and_speed`.

**Contract (Docstring):** Parses the limits of a `joint` element.

A continuous joint turns without end, so it is given no position limits.

**Parameters:**
- `element`: `ElementTree.Element` — The `joint` element to parse.
- `joint_type`: `SdfJointType` — The declared type of the joint.
- `joint_name`: `str` — The name of the joint, used to report a negative velocity.

**Returns:** `DegreeOfFreedomLimits` — The limits of the joint's degree of freedom.

**Implementation Details:**
- Key calls: `DegreeOfFreedomLimits.from_position_range_and_speed`, `NegativeConnectionVelocity`, `self.parse_optional_float`, `DegreeOfFreedomLimits`, `element.find`
- Raises: `NegativeConnectionVelocity`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:777 (GazeboParser.parse_joint)`

#### `GazeboParser.parse_dynamics`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:L868-L883`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py#L868-L883) (16 LOC)

```python
def parse_dynamics(self, element: ElementTree.Element | None) -> JointDynamics
```

**Explanation:** Parses a `dynamics` element.

Properties the joint leaves undeclared keep their default.

**Parameters:**
- `element`: `ElementTree.Element | None` — The `dynamics` element to parse.

**Returns:** `JointDynamics` — The dynamic properties of the joint.

**Implementation Details:**
- Key calls: `JointDynamics`, `self.parse_float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:778 (GazeboParser.parse_joint)`

#### `GazeboParser.parse_pose`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:L887-L920`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py#L887-L920) (34 LOC)

```python
def parse_pose(self, element: ElementTree.Element | None, reference_frame: Body | None=None) -> HomogeneousTransformationMatrix
```

**Explanation:** Parses an SDF `<pose>` element containing six whitespace-separated `x y z r p y` floats into a `HomogeneousTransformationMatrix` expressed in `reference_frame`, returning the identity matrix when `element` is `None`. It raises `UnsupportedPoseReference` if either legacy `frame` or SDF 1.7+ `relative_to` attributes are non-empty, and `MalformedPose` if the text does not contain exactly six values.

**Contract (Docstring):** Parses a `pose` element.

Both the `frame` attribute of SDF below 1.7 and the `relative_to` attribute
of later versions are read, and both are only supported when they are empty,
which is the default frame of the element the pose belongs to.

**Parameters:**
- `element`: `ElementTree.Element | None` — The `pose` element to parse.
- `reference_frame`: `Body | None` = `None` — The frame the pose is expressed in.

**Returns:** `HomogeneousTransformationMatrix` — The pose, or the identity if the element is absent.

**Implementation Details:**
- Key calls: `HomogeneousTransformationMatrix.from_xyz_rpy`, `float`, `len`, `MalformedPose`, `text.split`, `element.get(attribute, '').strip`, `element.get`, `UnsupportedPoseReference`, `HomogeneousTransformationMatrix`
- Raises: `MalformedPose` (If the pose does not hold 6 values.); `UnsupportedPoseReference` (If the pose refers to a named frame.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (7 sites) (cross-pkg: 0, intra-pkg: 7, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:307 (GazeboParser.attach_contained_models)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:299 (GazeboParser.attach_contained_models)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:341 (GazeboParser.attach_included_model)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:468 (GazeboParser.parse_model)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:619 (GazeboParser.parse_inertial)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:654 (GazeboParser.parse_shapes)` (+1 more)

#### `GazeboParser.parse_vector`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:L923-L928`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py#L923-L928) (6 LOC)

```python
@staticmethod
def parse_vector(text: str | None) -> list[float]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `text`: `str | None` — Whitespace separated numbers.

**Returns:** `list[float]` — The numbers the text holds.

**Implementation Details:**
- Key calls: `float`, `(text or '').split`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:678 (GazeboParser.parse_geometry)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:704 (GazeboParser.parse_geometry)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:828 (GazeboParser.parse_axis)`

#### `GazeboParser.parse_boolean`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:L931-L938`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py#L931-L938) (8 LOC)

```python
@classmethod
def parse_boolean(cls, element: ElementTree.Element | None) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `element`: `ElementTree.Element | None` — The element holding the flag.

**Returns:** `bool` — Whether the element is present and set.

**Implementation Details:**
- Key calls: `(element.text or '').strip().lower`, `(element.text or '').strip`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:308 (GazeboParser.attach_contained_models)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:350 (GazeboParser.attach_included_model)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:478 (GazeboParser.parse_model)`

#### `GazeboParser.parse_float`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:L941-L953`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py#L941-L953) (13 LOC)

```python
@staticmethod
def parse_float(element: ElementTree.Element | None, name: str, default: float) -> float
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `element`: `ElementTree.Element | None` — The element holding the value as a child.
- `name`: `str` — The name of the child element.
- `default`: `float` — The value to use when the child is absent.

**Returns:** `float` — The value of the child element.

**Implementation Details:**
- Key calls: `float`, `element.findtext`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (12 sites) (cross-pkg: 0, intra-pkg: 12, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:627 (GazeboParser.parse_inertial)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:626 (GazeboParser.parse_inertial)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:625 (GazeboParser.parse_inertial)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:624 (GazeboParser.parse_inertial)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:623 (GazeboParser.parse_inertial)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:622 (GazeboParser.parse_inertial)` (+6 more)

#### `GazeboParser.parse_optional_float`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:L956-L963`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py#L956-L963) (8 LOC)

```python
@staticmethod
def parse_optional_float(element: ElementTree.Element, name: str) -> float | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `element`: `ElementTree.Element` — The element holding the value as a child.
- `name`: `str` — The name of the child element.

**Returns:** `float | None` — The value of the child element, or `None` if it is absent.

**Implementation Details:**
- Key calls: `float`, `element.findtext`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:854 (GazeboParser.parse_limits)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:853 (GazeboParser.parse_limits)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:856 (GazeboParser.parse_limits)`

### Class `MissingRootElement`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:L967-L981`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py#L967-L981) | **Bases:** `ParsingError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

Raised when a description file contains none of the expected root elements.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `expected_elements` | `list[str]` | `field(kw_only=True, default_factory=list)` | The element names that were searched for. |

#### `MissingRootElement.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:L977-L978`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py#L977-L978) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `', '.join`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.exceptions.ParsingError.error_message`, `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `MissingRootElement.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:L980-L981`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py#L980-L981) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.exceptions.ParsingError.suggest_correction`, `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `MalformedPose`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:L985-L999`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py#L985-L999) | **Bases:** `ParsingError` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

Raised when a pose does not consist of a position and roll-pitch-yaw triple.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `text` | `str` | `field(kw_only=True)` | The pose text that could not be interpreted. |

#### `MalformedPose.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:L995-L996`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py#L995-L996) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.exceptions.ParsingError.error_message`, `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `MalformedPose.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:L998-L999`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py#L998-L999) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.exceptions.ParsingError.suggest_correction`, `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UnsupportedJointType`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:L1003-L1029`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py#L1003-L1029) | **Bases:** `ParsingError` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 2 test

Raised when a parsed joint uses a type that has no connection counterpart.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `joint_name` | `str` | `field(kw_only=True)` | The name of the joint that could not be mapped. |
| `joint_type` | `str` | `field(kw_only=True)` | The joint type that is not supported. |
| `supported_types` | `list[str]` | `field(kw_only=True, default_factory=list)` | The joint types that can be mapped to connections. |

#### `UnsupportedJointType.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:L1023-L1024`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py#L1023-L1024) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.exceptions.ParsingError.error_message`, `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnsupportedJointType.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:L1026-L1029`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py#L1026-L1029) (4 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Implementation Details:**
- Key calls: `', '.join`, `sorted`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.exceptions.ParsingError.suggest_correction`, `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UnsupportedGeometryType`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:L1033-L1054`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py#L1033-L1054) | **Bases:** `ParsingError` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 2 test

Raised when a parsed geometry uses a shape that has no counterpart.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `geometry_type` | `str` | `field(kw_only=True)` | The geometry type that is not supported. |
| `supported_types` | `list[str]` | `field(kw_only=True, default_factory=list)` | The geometry types that can be mapped to shapes. |

#### `UnsupportedGeometryType.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:L1048-L1049`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py#L1048-L1049) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.exceptions.ParsingError.error_message`, `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnsupportedGeometryType.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:L1051-L1054`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py#L1051-L1054) (4 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Implementation Details:**
- Key calls: `', '.join`, `sorted`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.exceptions.ParsingError.suggest_correction`, `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UnsupportedPoseReference`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:L1058-L1083`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py#L1058-L1083) | **Bases:** `ParsingError` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 3 test

Raised when a pose is expressed relative to a named frame.

Poses are only supported with their default reference, which is the frame of the
element the pose belongs to.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `attribute` | `str` | `field(kw_only=True)` | The attribute carrying the frame reference, `frame` or `relative_to`. |
| `reference` | `str` | `field(kw_only=True)` | The referenced frame. |

#### `UnsupportedPoseReference.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:L1076-L1080`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py#L1076-L1080) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.exceptions.ParsingError.error_message`, `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnsupportedPoseReference.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:L1082-L1083`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py#L1082-L1083) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.exceptions.ParsingError.suggest_correction`, `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UnsupportedAxisReference`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:L1087-L1109`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py#L1087-L1109) | **Bases:** `ParsingError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 3 test

Raised when a joint axis is expressed in a frame other than the joint frame.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `joint_name` | `str` | `field(kw_only=True)` | The name of the joint whose axis could not be interpreted. |
| `reference` | `str` | `field(kw_only=True)` | The frame the axis is expressed in. |

#### `UnsupportedAxisReference.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:L1102-L1106`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py#L1102-L1106) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.exceptions.ParsingError.error_message`, `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnsupportedAxisReference.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:L1108-L1109`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py#L1108-L1109) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.exceptions.ParsingError.suggest_correction`, `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
