[Master Index](../../../README.md) / [Package Guide (`robokudo`)](../../README.md)

# Module `robokudo.world_descriptor`

- **Source:** [`robokudo/src/robokudo/world_descriptor.py`](../../../../../robokudo/src/robokudo/world_descriptor.py) (281 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 5 classes, 0 top-level functions, 6 total functions/methods (5 active, 1 test-only, 0 unreferenced)

## Overview

Defines RoboKudo's declarative `semantic_digital_twin` scene-building framework: `ObjectSpec`, `RegionSpec`, `CameraPlacement`, the `PredefinedObject` semantic annotation, and `BaseWorldDescriptor` (`build_objects`, `build_regions`, `build_camera`, `_center_mesh_origin`, `get_predefined_object_bodies`) used by world descriptors and ray-tracing demos.

> **Module docstring:** World descriptor for RoboKudo.

This module provides classes for describing a world with predefined objects and regions.
It builds semantic_digital_twin entities into a shared World instance.

## Contents

- **Classes:** [`ObjectSpec`](#class-objectspec) (0 methods), [`RegionSpec`](#class-regionspec) (0 methods), [`CameraPlacement`](#class-cameraplacement) (0 methods), [`PredefinedObject`](#class-predefinedobject) (0 methods), [`BaseWorldDescriptor`](#class-baseworlddescriptor) (6 methods)

## Classes

### Class `ObjectSpec`

**Source:** [`robokudo/src/robokudo/world_descriptor.py:L40-L59`](../../../../../robokudo/src/robokudo/world_descriptor.py#L40-L59) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 11 prod, 0 test

Data structure to define typical object properties for predefined objects.

Will be consumed by BaseWorldDescriptor.build_objects to create a world and the
corresponding connections.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `str` | *(required)* |  |
| `pose` | `HomogeneousTransformationMatrix` | *(required)* |  |
| `mesh_path` | `Path \| None` | `None` |  |
| `box_scale` | `Scale \| None` | `None` |  |
| `cylinder_width` | `float \| None` | `None` |  |
| `cylinder_height` | `float \| None` | `None` |  |
| `center_mesh` | `bool` | `True` |  |
| `color` | `Color` | `field(default_factory=lambda: Color.from_rgba(red=0.1, green=0.2, blue=0.8, opacity=1.0))` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `RegionSpec`

**Source:** [`robokudo/src/robokudo/world_descriptor.py:L63-L75`](../../../../../robokudo/src/robokudo/world_descriptor.py#L63-L75) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 7 prod, 2 test

Data structure to define typical properties for predefined regions.

Will be consumed by BaseWorldDescriptor.build_regions to create regions and their
connections.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `str` | *(required)* |  |
| `pose` | `HomogeneousTransformationMatrix` | *(required)* |  |
| `box_scale` | `Scale` | *(required)* |  |
| `parent_name` | `str \| None` | `None` |  |
| `color` | `Color` | `field(default_factory=Color)` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `CameraPlacement`

**Source:** [`robokudo/src/robokudo/world_descriptor.py:L79-L92`](../../../../../robokudo/src/robokudo/world_descriptor.py#L79-L92) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 6 test

Describe a standalone camera and its pose relative to a parent body.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `camera` | `Camera` | *(required)* | Camera annotation whose optical root will be attached to the parent. |
| `parent_T_camera` | `HomogeneousTransformationMatrix` | *(required)* | Optical-frame pose relative to the selected parent body. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PredefinedObject`

**Source:** [`robokudo/src/robokudo/world_descriptor.py:L96-L101`](../../../../../robokudo/src/robokudo/world_descriptor.py#L96-L101) | **Bases:** `SemanticAnnotation` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 9 prod, 5 test

Marks a body as one of the objects a world descriptor places in the world.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `body` | `Body` | `field(default=None)` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `BaseWorldDescriptor`

**Source:** [`robokudo/src/robokudo/world_descriptor.py:L104-L281`](../../../../../robokudo/src/robokudo/world_descriptor.py#L104-L281) | **Class references:** 12 prod, 8 test

Base class for describing a world with predefined objects and regions.

#### `BaseWorldDescriptor.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/world_descriptor.py:L109-L128`](../../../../../robokudo/src/robokudo/world_descriptor.py#L109-L128) (20 LOC)

```python
def __init__(self, world: World | None=None, root_name: str='descriptor_world_root', root_prefix: str | None='world') -> None
```

**Explanation:** Initialize a world descriptor.

**Parameters:**
- `world`: `World | None` = `None` — Optional shared World instance. If not provided, a new World is created.
- `root_name`: `str` = `'descriptor_world_root'` — Name of the root body if a new root must be created.
- `root_prefix`: `str | None` = `'world'` — Prefix for the root body name (None for no prefix).

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.world`
- Key calls: `self.world.is_empty`, `Body`, `PrefixedName`, `self.world.modify_world`, `self.world.add_body`, `World`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Overridden by: `robokudo.descriptors.worlds.world_iai_kitchen20.WorldDescriptor.__init__`, `robokudo.descriptors.worlds.world_semdt_raytracer_cylinders.WorldDescriptor.__init__`, `robokudo.descriptors.worlds.world_semdt_raytracer_tabletop.WorldDescriptor.__init__`
- Intra-package callers: `robokudo/src/robokudo/descriptors/worlds/world_iai_kitchen20.py:26 (WorldDescriptor.__init__)`, `robokudo/src/robokudo/descriptors/worlds/world_semdt_raytracer_cylinders.py:40 (WorldDescriptor.__init__)`, `robokudo/src/robokudo/descriptors/worlds/world_semdt_raytracer_tabletop.py:44 (WorldDescriptor.__init__)`

#### `BaseWorldDescriptor._center_mesh_origin`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/world_descriptor.py:L131-L141`](../../../../../robokudo/src/robokudo/world_descriptor.py#L131-L141) (11 LOC)

```python
@staticmethod
def _center_mesh_origin(*, mesh: Mesh) -> None
```

**Explanation:** Shift mesh origin to the center of its local bounding box.

**Parameters:**
- `mesh`: `Mesh`

**Returns:** `None`

**Implementation Details:**
- Key calls: `HomogeneousTransformationMatrix.from_xyz_rpy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/world_descriptor.py:162 (BaseWorldDescriptor.build_objects)`

#### `BaseWorldDescriptor.build_objects`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/world_descriptor.py:L143-L202`](../../../../../robokudo/src/robokudo/world_descriptor.py#L143-L202) (60 LOC)

```python
def build_objects(self, *, root: Body, specs: list[Any]) -> dict[str, Connection6DoF]
```

**Explanation:** Populates `self.world` with `PredefinedObject` bodies constructed from a list of `ObjectSpec` entries attached under `root`. Inside a first `world.modify_world()` block, builds geometry from either a centered/uncentered `Mesh` (with its local AABB as collision), a `Box`, or a `Cylinder` (raising `ObjectGeometryMissing` if none specified), attaches each `Body` via `Connection6DoF.create_with_dofs`, and adds a `PredefinedObject` semantic annotation; then applies `spec.pose` to each connection's `origin` in a second `modify_world()` block after forward kinematics compilation.

**Contract (Docstring):** Create bodies, connections, annotations, and poses from object specs.

**Parameters:**
- `root`: `Body`
- `specs`: `list[Any]`

**Returns:** `dict[str, Connection6DoF]`

**Implementation Details:**
- Key calls: `self.world.modify_world`, `Mesh`, `HomogeneousTransformationMatrix`, `str`, `self._center_mesh_origin`, `mesh.local_frame_bounding_box.as_shape`, `ShapeCollection`, `Box`, `Cylinder`, `float` (+7 more)
- Raises: `ObjectGeometryMissing`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/descriptors/worlds/world_iai_kitchen20.py:64 (WorldDescriptor.__init__)`, `robokudo/src/robokudo/descriptors/worlds/world_semdt_raytracer_cylinders.py:106 (WorldDescriptor.__init__)`, `robokudo/src/robokudo/descriptors/worlds/world_semdt_raytracer_tabletop.py:103 (WorldDescriptor.__init__)`

#### `BaseWorldDescriptor.build_regions`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/world_descriptor.py:L204-L241`](../../../../../robokudo/src/robokudo/world_descriptor.py#L204-L241) (38 LOC)

```python
def build_regions(self, *, root: Body, specs: list[RegionSpec]) -> dict[str, Connection6DoF]
```

**Explanation:** Populates `self.world` with semantic `Region` volumes defined by a list of `RegionSpec` entries. Creates each `Region` with a box `ShapeCollection` whose `reference_frame` is the region itself, resolves its parent body (`root` or named body via `get_bodies_by_name`, raising `RegionParentMissing` if absent), attaches it with `Connection6DoF.create_with_dofs`, and sets each connection's `origin = spec.pose` in a follow-up `modify_world()` block.

**Contract (Docstring):** Create regions and connections from region specs.

**Parameters:**
- `root`: `Body`
- `specs`: `list[RegionSpec]`

**Returns:** `dict[str, Connection6DoF]`

**Implementation Details:**
- Key calls: `self.world.modify_world`, `Box`, `Region`, `PrefixedName`, `ShapeCollection`, `area.append`, `self.world.get_bodies_by_name`, `len`, `RegionParentMissing`, `Connection6DoF.create_with_dofs` (+1 more)
- Raises: `RegionParentMissing`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/descriptors/worlds/world_iai_kitchen20.py:65 (WorldDescriptor.__init__)`, `robokudo/src/robokudo/descriptors/worlds/world_semdt_raytracer_cylinders.py:107 (WorldDescriptor.__init__)`, `robokudo/src/robokudo/descriptors/worlds/world_semdt_raytracer_tabletop.py:166 (WorldDescriptor.__init__)`
- Test references: `test/robokudo_test/test_utils_region.py:44 (TestUtilsRegion.world_and_region)`

#### `BaseWorldDescriptor.build_camera`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/world_descriptor.py:L243-L267`](../../../../../robokudo/src/robokudo/world_descriptor.py#L243-L267) (25 LOC)

```python
def build_camera(self, *, parent: Body, placement: CameraPlacement) -> Camera
```

**Explanation:** Attaches a `semantic_digital_twin` `Camera` defined by `placement` onto `parent` inside `self.world`. In the first `world.modify_world()` block, creates and adds a `Connection6DoF` linking `parent` to `camera.root` and registers the `Camera` semantic annotation; in a second `modify_world()` block, assigns `connection.origin` to `placement.parent_T_camera` bound between `parent` and `camera.root`.

**Contract (Docstring):** Attach and register the supplied camera at its parent-relative optical pose.

**Parameters:**
- `parent`: `Body` — Body to which the detached optical root is attached.
- `placement`: `CameraPlacement` — Camera annotation and its optical pose relative to the parent.

**Returns:** `Camera` — The supplied camera annotation registered in this descriptor's world.

**Implementation Details:**
- Key calls: `self.world.modify_world`, `HomogeneousTransformationMatrix`, `Connection6DoF.create_with_dofs`, `self.world.add_connection`, `self.world.add_semantic_annotation`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 3)
- Intra-package callers: `robokudo/src/robokudo/descriptors/worlds/world_semdt_raytracer_cylinders.py:109 (WorldDescriptor.__init__)`, `robokudo/src/robokudo/descriptors/worlds/world_semdt_raytracer_tabletop.py:168 (WorldDescriptor.__init__)`
- Test references: `test/robokudo_test/test_camera_placement.py:57 (test_camera_placement_registers_supplied_annotation_and_root)`, `test/robokudo_test/test_camera_placement.py:75 (test_camera_placement_uses_parent_relative_optical_pose)`, `test/robokudo_test/test_camera_placement.py:100 (test_camera_placement_follows_parent_motion)`

#### `BaseWorldDescriptor.get_predefined_object_bodies`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`robokudo/src/robokudo/world_descriptor.py:L269-L281`](../../../../../robokudo/src/robokudo/world_descriptor.py#L269-L281) (13 LOC)

```python
def get_predefined_object_bodies(self) -> list[Body]
```

**Explanation:** Get list of pre-defined objects.

**Returns:** `list[Body]` — Returns `list([predefined_object.body for predefined_object in predefined_object_annotations])`.

**Implementation Details:**
- Key calls: `list`, `self.world.get_semantic_annotations_by_type`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/robokudo_test/test_world_descriptor.py:56 (test_get_predefined_object_bodies)`
