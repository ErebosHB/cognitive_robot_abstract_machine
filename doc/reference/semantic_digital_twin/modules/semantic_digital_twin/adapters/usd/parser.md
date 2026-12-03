[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.adapters.usd.parser`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py) (1434 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 19 classes, 2 top-level functions, 53 total functions/methods (53 active, 0 test-only, 0 unreferenced)

## Overview

Implements `USDStageParser`, `USDParser`, `USDComponentParser`, and `USDMeshShapeBuilder` (plus fallback mocks when `pxr` is absent) to parse OpenUSD stages—including `UsdPhysics` joints, `MassAPI` inertials, instance proxies, and `UsdShade` textures—into `World` instances.

> **Module docstring:** Reading USD stages into worlds.

## Contents

- **Top-Level Functions:** [`_usd_pose_to_transform`](#_usd_pose_to_transform), [`_decompose_local_transform`](#_decompose_local_transform)
- **Classes:** [`_MockedUSDPrim`](#class-_mockedusdprim) (0 methods), [`_MockedUSDStage`](#class-_mockedusdstage) (0 methods), [`_MockedUSDModule`](#class-_mockedusdmodule) (0 methods), [`_MockedGfMatrix4d`](#class-_mockedgfmatrix4d) (0 methods), [`_MockedGfModule`](#class-_mockedgfmodule) (0 methods), [`USDGeomPrimType`](#class-usdgeomprimtype) (1 methods), [`USDPhysicsJointType`](#class-usdphysicsjointtype) (2 methods), [`USDAxis`](#class-usdaxis) (1 methods), [`USDShapeBuilder`](#class-usdshapebuilder) (1 methods), [`USDCubeShapeBuilder`](#class-usdcubeshapebuilder) (1 methods), [`USDSphereShapeBuilder`](#class-usdsphereshapebuilder) (1 methods), [`USDCylinderShapeBuilder`](#class-usdcylindershapebuilder) (1 methods), [`USDMeshShapeBuilder`](#class-usdmeshshapebuilder) (5 methods), [`USDJointedLinks`](#class-usdjointedlinks) (0 methods), [`USDStageParser`](#class-usdstageparser) (23 methods), [`USDParser`](#class-usdparser) (4 methods), [`USDSceneContent`](#class-usdscenecontent) (0 methods), [`USDComponent`](#class-usdcomponent) (0 methods), [`USDComponentParser`](#class-usdcomponentparser) (11 methods)

## Top-Level Functions

### `_usd_pose_to_transform`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L144-L166`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L144-L166) (23 LOC)

```python
def _usd_pose_to_transform(position: Gf.Vec3d, rotation: Gf.Quatf, **kwargs) -> HomogeneousTransformationMatrix
```

**Explanation:** Build a transform from a USD position and quaternion rotation.

**Parameters:**
- `position`: `Gf.Vec3d` — The translation.
- `rotation`: `Gf.Quatf` — The rotation.
- `**kwargs` — Forwarded to `HomogeneousTransformationMatrix.from_xyz_quaternion` (typically `reference_frame`/`child_frame`).

**Returns:** `HomogeneousTransformationMatrix` — The built transform.

**Implementation Details:**
- Key calls: `HomogeneousTransformationMatrix.from_xyz_quaternion`, `rotation.GetReal`, `rotation.GetImaginary`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:188 (_decompose_local_transform)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:835 (USDStageParser._describe_joint)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:843 (USDStageParser._describe_joint)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:976 (USDStageParser._parse_inertial)`

### `_decompose_local_transform`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L169-L189`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L169-L189) (21 LOC)

```python
def _decompose_local_transform(prim: Usd.Prim, link_to_world: Gf.Matrix4d) -> tuple[HomogeneousTransformationMatrix, Gf.Vec3d]
```

**Explanation:** Decompose a prim's pose relative to its enclosing link into a rigid transform and a
scale, regardless of how the prim's `xformOpOrder` was authored.

**Parameters:**
- `prim`: `Usd.Prim` — The prim whose pose to decompose.
- `link_to_world`: `Gf.Matrix4d` — The enclosing link's local-to-world transform.

**Returns:** `tuple[HomogeneousTransformationMatrix, Gf.Vec3d]` — The prim's rigid pose relative to the link (with no `reference_frame` set - the caller sets it), and its scale relative to the link.

**Implementation Details:**
- Key calls: `transform.GetScale`, `_usd_pose_to_transform`, `transform.GetRotation().GetQuat`, `transform.GetRotation`, `transform.GetTranslation`, `Gf.Transform`, `link_to_world.GetInverse`, `UsdGeom.Xformable(prim).ComputeLocalToWorldTransform`, `UsdGeom.Xformable`, `Usd.TimeCode.Default`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:304 (USDCubeShapeBuilder.build)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:322 (USDSphereShapeBuilder.build)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:339 (USDCylinderShapeBuilder.build)`

## Classes

### Class `_MockedUSDPrim`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L87-L90`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L87-L90) | **Bases:** `MockedClass` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

Mocked class for Usd.Prim in pxr.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `_MockedUSDStage`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L94-L97`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L94-L97) | **Bases:** `MockedClass` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

Mocked class for Usd.Stage in pxr.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `_MockedUSDModule`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L101-L107`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L101-L107) | **Bases:** `MockedModule` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

Mocked module for pxr.Usd.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `Prim` | `type[_MockedUSDPrim]` | `_MockedUSDPrim` |  |
| `Stage` | `type[_MockedUSDStage]` | `_MockedUSDStage` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `_MockedGfMatrix4d`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L111-L114`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L111-L114) | **Bases:** `MockedClass` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

Mocked class for Gf.Matrix4d in pxr.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `_MockedGfModule`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L118-L123`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L118-L123) | **Bases:** `MockedModule` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

Mocked module for pxr.Gf.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `Matrix4d` | `type[_MockedGfMatrix4d]` | `_MockedGfMatrix4d` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `USDGeomPrimType`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L192-L217`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L192-L217) | **Bases:** `StrEnum` | **Class references:** 3 prod, 0 test

The USD prim type names (`UsdGeom.Xxx.Define`'s `Xxx`) this parser builds a
Shape for.

#### `USDGeomPrimType.create_shape`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L203-L217`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L203-L217) (15 LOC)

```python
def create_shape(self, prim: Usd.Prim, link_to_world: Gf.Matrix4d) -> Shape
```

**Explanation:** Creates the Shape a prim of this type describes.

**Parameters:**
- `prim`: `Usd.Prim` — The prim to create a shape for.
- `link_to_world`: `Gf.Matrix4d` — The enclosing link's local-to-world transform.

**Returns:** `Shape` — The created shape.

**Implementation Details:**
- Key calls: `builders[self](prim, link_to_world).build`, `builders[self]`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:781 (USDStageParser._create_shape)`

### Class `USDPhysicsJointType`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L220-L247`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L220-L247) | **Bases:** `StrEnum` | **Class references:** 4 prod, 0 test

The USD physics joint prim type names this parser builds a Connection for.

#### `USDPhysicsJointType.connection_specification_type`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L230-L238`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L230-L238) (9 LOC)

```python
@property
def connection_specification_type(self) -> type[ConnectionSpecification]
```

**Explanation:** Read-only property returning `{USDPhysicsJointType.FIXED: FixedConnectionSpecification, USDPhysicsJointType.REVOLUTE: ScrewAxisConnectionSpecification, USDPhysicsJointType.PRISMATIC: ScrewAxisConnectionSpecific`.

**Returns:** `type[ConnectionSpecification]` — The specification of the connection this joint type becomes.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:817 (USDStageParser._describe_joint)`

#### `USDPhysicsJointType.create_screw_axis`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L240-L247`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L240-L247) (8 LOC)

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
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:881 (USDStageParser._describe_joint)`

### Class `USDAxis`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L250-L270`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L250-L270) | **Bases:** `StrEnum` | **Class references:** 3 prod, 0 test

A USD local-frame axis token, as authored on a joint's `axis` attribute or a
`UsdGeom.Cylinder`'s.

#### `USDAxis.vector`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L260-L270`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L260-L270) (11 LOC)

```python
def vector(self, reference_frame: Body) -> Vector3
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `reference_frame`: `Body` — The frame the returned vector is expressed in.

**Returns:** `Vector3` — The unit vector this axis token denotes.

**Implementation Details:**
- Key calls: `Vector3`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:865 (USDStageParser._describe_joint)`

### Class `USDShapeBuilder`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L274-L294`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L274-L294) | **Bases:** `ABC` | **Decorators:** `@dataclass` | **Class references:** 5 prod, 0 test

Builds the `semantic_digital_twin.world_description.geometry.Shape` one USD
geometry prim describes, relative to its enclosing link.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `prim` | `Usd.Prim` | *(required)* | The prim to build a shape for. |
| `link_to_world` | `Gf.Matrix4d` | *(required)* | The enclosing link's local-to-world transform. |

#### `USDShapeBuilder.build`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L291-L294`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L291-L294) (4 LOC)

```python
@abstractmethod
def build(self) -> Shape
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `Shape` — The shape `prim` describes.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `semantic_digital_twin.adapters.usd.parser.USDCubeShapeBuilder.build`, `semantic_digital_twin.adapters.usd.parser.USDSphereShapeBuilder.build`, `semantic_digital_twin.adapters.usd.parser.USDCylinderShapeBuilder.build`, `semantic_digital_twin.adapters.usd.parser.USDMeshShapeBuilder.build`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:217 (USDGeomPrimType.create_shape)`

### Class `USDCubeShapeBuilder`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L298-L309`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L298-L309) | **Bases:** `USDShapeBuilder` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

Builds the Box shape a `UsdGeom.Cube` prim describes.

#### `USDCubeShapeBuilder.build`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L303-L309`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L303-L309) (7 LOC)

```python
def build(self) -> Box
```

**Explanation:** Implementation defined in source.

**Returns:** `Box` — The shape `prim` describes.

**Implementation Details:**
- Key calls: `Box`, `Scale`, `UsdGeom.Cube(self.prim).GetSizeAttr().Get`, `UsdGeom.Cube(self.prim).GetSizeAttr`, `UsdGeom.Cube`, `_decompose_local_transform`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.adapters.usd.parser.USDShapeBuilder.build`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:217 (USDGeomPrimType.create_shape)`

### Class `USDSphereShapeBuilder`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L313-L325`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L313-L325) | **Bases:** `USDShapeBuilder` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

Builds the Sphere shape a `UsdGeom.Sphere` prim describes.

A sphere has no per-axis size, so a non-uniform scale is approximated by its average
factor across the three axes.

#### `USDSphereShapeBuilder.build`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L321-L325`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L321-L325) (5 LOC)

```python
def build(self) -> Sphere
```

**Explanation:** Implementation defined in source.

**Returns:** `Sphere` — The shape `prim` describes.

**Implementation Details:**
- Key calls: `Sphere`, `UsdGeom.Sphere(self.prim).GetRadiusAttr().Get`, `UsdGeom.Sphere(self.prim).GetRadiusAttr`, `UsdGeom.Sphere`, `_decompose_local_transform`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.adapters.usd.parser.USDShapeBuilder.build`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:217 (USDGeomPrimType.create_shape)`

### Class `USDCylinderShapeBuilder`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L329-L359`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L329-L359) | **Bases:** `USDShapeBuilder` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

Builds the Cylinder shape a `UsdGeom.Cylinder` prim describes.

`semantic_digital_twin.world_description.geometry.Cylinder` is always
aligned with its local Z axis, so a cylinder authored along X or Y gets an extra
rotation folded into its origin to align it.

#### `USDCylinderShapeBuilder.build`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L338-L359`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L338-L359) (22 LOC)

```python
def build(self) -> Cylinder
```

**Explanation:** Implementation defined in source.

**Returns:** `Cylinder` — The shape `prim` describes.

**Implementation Details:**
- Key calls: `Cylinder`, `usd_cylinder.GetRadiusAttr().Get`, `usd_cylinder.GetRadiusAttr`, `usd_cylinder.GetHeightAttr().Get`, `usd_cylinder.GetHeightAttr`, `HomogeneousTransformationMatrix.from_xyz_rpy`, `HomogeneousTransformationMatrix`, `usd_cylinder.GetAxisAttr().Get`, `usd_cylinder.GetAxisAttr`, `UsdGeom.Cylinder` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.adapters.usd.parser.USDShapeBuilder.build`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:217 (USDGeomPrimType.create_shape)`

### Class `USDMeshShapeBuilder`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L363-L491`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L363-L491) | **Bases:** `USDShapeBuilder` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 12 test

Builds the Mesh shape one USD mesh prim describes, positioned relative to its link.

Applied directly to the raw vertex positions rather than split into a rotation,
translation, and `semantic_digital_twin.world_description.geometry.Scale`
for the shape's origin, since a mesh's local-to-link transform can carry a non-
uniform scale or shear: decomposing a general affine transform into
translation/rotation/scale is ill-posed in the presence of shear, while applying the
matrix to the points themselves is exact regardless.

#### `USDMeshShapeBuilder.build`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L375-L402`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L375-L402) (28 LOC)

```python
def build(self) -> Mesh
```

**Explanation:** Builds a `Mesh` shape from a `UsdGeom.Mesh` prim by computing `mesh_to_link = mesh_to_world * link_to_world.GetInverse()`, transforming mesh points into the link frame, triangulating polygons via `_triangulate`, resolving optional diffuse texture and per-vertex UVs, and returning `Mesh.from_trimesh`.

**Returns:** `Mesh` — The shape `prim` describes.

**Implementation Details:**
- Key calls: `Mesh.from_trimesh`, `HomogeneousTransformationMatrix`, `faces.reshape`, `self._uv_coordinates`, `self._diffuse_texture_path`, `trimesh.Trimesh`, `self._triangulate`, `mesh_geometry.GetFaceVertexCountsAttr().Get`, `mesh_geometry.GetFaceVertexCountsAttr`, `mesh_geometry.GetFaceVertexIndicesAttr().Get` (+10 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 3)
- Overrides: `semantic_digital_twin.adapters.usd.parser.USDShapeBuilder.build`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:217 (USDGeomPrimType.create_shape)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_usd.py:494 (test_create_mesh_shape_applies_a_non_uniform_scale)`, `test/semantic_digital_twin_test/test_adapters/test_usd.py:701 (test_create_mesh_shape_applies_the_bound_texture)`, `test/semantic_digital_twin_test/test_adapters/test_usd.py:715 (test_create_mesh_shape_has_no_texture_without_a_bound_material)`

#### `USDMeshShapeBuilder._transform_points`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L405-L416`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L405-L416) (12 LOC)

```python
@staticmethod
def _transform_points(points: NDArray[np.float64], matrix: Gf.Matrix4d) -> NDArray[np.float64]
```

**Explanation:** Applies a USD transform to an array of points.

**Parameters:**
- `points`: `NDArray[np.float64]` — An `(n, 3)` array of points in the transform's source frame.
- `matrix`: `Gf.Matrix4d` — The transform to apply.

**Returns:** `NDArray[np.float64]` — An `(n, 3)` array of the transformed points.

**Implementation Details:**
- Key calls: `np.array`, `np.concatenate`, `np.ones`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:383 (USDMeshShapeBuilder.build)`

#### `USDMeshShapeBuilder._diffuse_texture_path`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L419-L447`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L419-L447) (29 LOC)

```python
@staticmethod
def _diffuse_texture_path(mesh_prim: Usd.Prim) -> str | None
```

**Explanation:** Walks a `UsdGeom.Mesh` prim's `UsdShade.MaterialBindingAPI` bound material -> surface output shader -> `diffuseColor` connected texture shader -> `file` asset input, returning `asset_path.resolvedPath` or `None` if no resolved diffuse texture exists.

**Contract (Docstring):** Resolves the file path of the diffuse texture bound to a mesh prim's material.

**Parameters:**
- `mesh_prim`: `Usd.Prim` — The mesh prim to look up.

**Returns:** `str | None` — The resolved path to the diffuse texture image, or `None` if the prim has no bound material, its surface shader has no `diffuseColor` input, or that input is not connected to a texture (e.g. a flat colour).

**Implementation Details:**
- Key calls: `file_input.Get`, `texture_shader.GetInput`, `UsdShade.Shader`, `diffuse_input.GetConnectedSource`, `surface_shader.GetInput`, `material.GetSurfaceOutput().GetConnectedSource`, `material.GetSurfaceOutput`, `UsdShade.MaterialBindingAPI(mesh_prim).ComputeBoundMaterial`, `UsdShade.MaterialBindingAPI`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:390 (USDMeshShapeBuilder.build)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_usd.py:665 (test_diffuse_texture_path_resolves_the_bound_texture)`, `test/semantic_digital_twin_test/test_adapters/test_usd.py:674 (test_diffuse_texture_path_is_none_without_a_bound_material)`

#### `USDMeshShapeBuilder._uv_coordinates`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L450-L470`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L450-L470) (21 LOC)

```python
@staticmethod
def _uv_coordinates(mesh_prim: Usd.Prim) -> NDArray[np.float64] | None
```

**Explanation:** Reads a mesh prim's per-point UV coordinates from its `st` primvar.

**Parameters:**
- `mesh_prim`: `Usd.Prim` — The mesh prim to look up.

**Returns:** `NDArray[np.float64] | None` — An `(n_points, 2)` array of UV coordinates, or `None` if the prim has no `st` primvar, or its interpolation is not per-point (`vertex`/`varying`).

**Implementation Details:**
- Key calls: `np.array`, `primvar.Get`, `primvar.GetInterpolation`, `primvar.IsDefined`, `UsdGeom.PrimvarsAPI(mesh_prim).GetPrimvar`, `UsdGeom.PrimvarsAPI`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:391 (USDMeshShapeBuilder.build)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_usd.py:683 (test_uv_coordinates_reads_the_per_point_st_primvar)`, `test/semantic_digital_twin_test/test_adapters/test_usd.py:692 (test_uv_coordinates_is_none_without_an_st_primvar)`

#### `USDMeshShapeBuilder._triangulate`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L473-L491`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L473-L491) (19 LOC)

```python
@staticmethod
def _triangulate(face_vertex_counts: Sequence[int], face_vertex_indices: Sequence[int]) -> NDArray[np.int64]
```

**Explanation:** Fan-triangulates a USD mesh's polygonal faces.

**Parameters:**
- `face_vertex_counts`: `Sequence[int]` — The number of vertices of each face.
- `face_vertex_indices`: `Sequence[int]` — The faces' vertex indices, flattened in `face_vertex_counts` order.

**Returns:** `NDArray[np.int64]` — An `(n, 3)` array of triangle vertex indices.

**Implementation Details:**
- Key calls: `np.array`, `range`, `triangles.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:384 (USDMeshShapeBuilder.build)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_usd.py:724 (test_triangulate_keeps_a_triangle_as_is)`, `test/semantic_digital_twin_test/test_adapters/test_usd.py:729 (test_triangulate_fans_a_quad_into_two_triangles)`, `test/semantic_digital_twin_test/test_adapters/test_usd.py:734 (test_triangulate_fans_a_pentagon_into_three_triangles)`, `test/semantic_digital_twin_test/test_adapters/test_usd.py:740 (test_triangulate_handles_multiple_faces_of_different_sizes)`

### Class `USDJointedLinks`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L495-L511`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L495-L511) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 6 prod, 0 test

The link bodies physics joints connect and the connections the joints describe,
built before any world is modified.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `link_bodies` | `dict[str, Body]` | `field(default_factory=dict)` | The link bodies, by the stage path of their root prim. |
| `connections` | `list[ConnectionSpecificationWithEndpoints]` | `field(default_factory=list)` | The connections the joints describe. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `USDStageParser`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L515-L1046`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L515-L1046) | **Bases:** `WorldModelParser`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Base for the parsers that turn a Universal Scene Description (USD) stage, read with
the `usd-core` package (`pxr`), into a world. The world keeps the up axis and
unit scale the stage declares in its metadata.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `stage` | `Usd.Stage` | *(required)* | The USD stage to parse, composed from all its layers (references, sublayers, ...); `from_file` opens one from a file. |
| `prefix` | `str \| None` | `None` | The prefix for every name used in this world. |
| `path_resolver` | `PathResolver` | `field(default_factory=CompositePathResolver)` | The path resolver used for the asset references of this stage. |

#### `USDStageParser.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L538-L543`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L538-L543) (6 LOC)

```python
def __post_init__(self)
```

**Explanation:** Defaults `prefix` to the file name stem of the stage's root layer.

**Implementation Details:**
- Mutates state: `self.prefix`
- Key calls: `Path`, `self.stage.GetRootLayer`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `USDStageParser.from_file`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L548-L566`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L548-L566) (19 LOC)

```python
@classmethod
def from_file(cls, file_path: str, prefix: str | None=None, path_resolver: PathResolver | None=None) -> Self
```

**Explanation:** Creates a parser for a USD stage file.

**Parameters:**
- `file_path`: `str` — The path of the stage file to parse.
- `prefix`: `str | None` = `None` — The prefix for every name used in this world.
- `path_resolver`: `PathResolver | None` = `None` — The resolver for the asset references of the stage.

**Returns:** `Self` — A parser for the described world.

**Implementation Details:**
- Key calls: `cls`, `Usd.Stage.Open`, `path_resolver.resolve`, `CompositePathResolver`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.world_source.WorldModelParser.from_file`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/artvip_dataset/loader.py:139 (ArtVipDatasetLoader.load)`

#### `USDStageParser.source_description`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L571-L577`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L571-L577) (7 LOC)

```python
@property
def source_description(self) -> str
```

**Explanation:** Read-only property returning `self.stage.GetRootLayer().identifier`.

**Returns:** `str` — A human-readable identifier of `stage`, used in error messages - its file path if it was opened from one, its in-memory layer identifier otherwise.

**Implementation Details:**
- Key calls: `self.stage.GetRootLayer`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (7 sites) (cross-pkg: 0, intra-pkg: 7, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:775 (USDStageParser._create_shape)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:812 (USDStageParser._describe_joint)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:824 (USDStageParser._describe_joint)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:1342 (USDComponentParser._joints_by_component)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:1364 (USDComponentParser._validate_joint_inside_component)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:1384 (USDComponentParser._validate_joint_inside_component)` (+1 more)

#### `USDStageParser._root_prim`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L581-L594`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L581-L594) (14 LOC)

```python
def _root_prim(self) -> Usd.Prim | None
```

**Explanation:** Implementation defined in source.

**Returns:** `Usd.Prim | None` — The stage's default prim, or its single top-level prim if it has no default prim and exactly one top-level prim, or `None` if neither identifies a single prim unambiguously.

**Implementation Details:**
- Key calls: `len`, `self._top_level_prims`, `default_prim.IsValid`, `self.stage.GetDefaultPrim`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:601 (USDStageParser._create_world_with_root_body)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:1002 (USDStageParser._attach_root_semantic_labels)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:1114 (USDParser._parse_jointless_stage)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:1306 (USDComponentParser._scene_root)`

#### `USDStageParser._create_world_with_root_body`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L596-L603`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L596-L603) (8 LOC)

```python
def _create_world_with_root_body(self) -> World
```

**Explanation:** Implementation defined in source.

**Returns:** `World` — A world whose root body is named after `_root_prim`, or after `prefix` if there is none.

**Implementation Details:**
- Key calls: `World.create_with_root_body`, `root_prim.GetName`, `self._root_prim`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:1089 (USDParser._parse_joint_graph)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:1113 (USDParser._parse_jointless_stage)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:1215 (USDComponentParser.create_world)`

#### `USDStageParser._top_level_prims`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L605-L609`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L605-L609) (5 LOC)

```python
def _top_level_prims(self) -> list[Usd.Prim]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[Usd.Prim]` — Every top-level prim of the stage (the pseudo-root's direct children).

**Implementation Details:**
- Key calls: `list`, `self.stage.GetPseudoRoot().GetChildren`, `self.stage.GetPseudoRoot`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:591 (USDStageParser._root_prim)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:1127 (USDParser._parse_jointless_stage)`

#### `USDStageParser._physics_joint_prims`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L611-L620`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L611-L620) (10 LOC)

```python
def _physics_joint_prims(self) -> list[Usd.Prim]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[Usd.Prim]` — Every `pxr.UsdPhysics.Joint` prim of the stage, those inside instances of instanceable prims included.

**Implementation Details:**
- Key calls: `self.stage.Traverse`, `Usd.TraverseInstanceProxies`, `prim.IsA`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:1071 (USDParser.create_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:1329 (USDComponentParser._joints_by_component)`

#### `USDStageParser._local_to_world`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L623-L631`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L623-L631) (9 LOC)

```python
@staticmethod
def _local_to_world(*, prim: Usd.Prim) -> Gf.Matrix4d
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `prim`: `Usd.Prim` — The prim whose transform to compute.

**Returns:** `Gf.Matrix4d` — The prim's transform relative to the stage's world frame, including its scale.

**Implementation Details:**
- Key calls: `UsdGeom.Xformable(prim).ComputeLocalToWorldTransform`, `UsdGeom.Xformable`, `Usd.TimeCode.Default`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:640 (USDStageParser._pose_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:1117 (USDParser._parse_jointless_stage)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:1141 (USDParser._create_joint_link_body)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:1379 (USDComponentParser._validate_joint_inside_component)`

#### `USDStageParser._pose_in_world`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L634-L643`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L634-L643) (10 LOC)

```python
@staticmethod
def _pose_in_world(*, prim: Usd.Prim) -> Gf.Matrix4d
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `prim`: `Usd.Prim` — The prim whose pose to compute.

**Returns:** `Gf.Matrix4d` — The prim's transform relative to the stage's world frame, without its scale.

**Implementation Details:**
- Key calls: `Gf.Matrix4d().SetTransform`, `Gf.Matrix4d`, `local_to_world.GetRotation`, `local_to_world.GetTranslation`, `Gf.Transform`, `USDStageParser._local_to_world`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:702 (USDStageParser._create_free_body)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:724 (USDStageParser._add_free_body)`

#### `USDStageParser._create_link_body`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L647-L682`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L647-L682) (36 LOC)

```python
def _create_link_body(self, *, link_prim: Usd.Prim, name: str, link_to_world: Gf.Matrix4d, excluded_prim_paths: frozenset[Sdf.Path]=frozenset()) -> Body
```

**Explanation:** Creates a `Body` for one USD rigid link prim by collecting all shapes in its subtree via `_shapes_in_subtree` (excluding `excluded_prim_paths`), assigning them to both `visual` and `collision`, and attaching optional `UsdPhysics.MassAPI` inertial properties via `_parse_inertial`.

**Contract (Docstring):** Creates the Body for one rigid link, with a Shape for every mesh/primitive in
its USD subtree and its `pxr.UsdPhysics.MassAPI` inertial properties, if
applied.

**Parameters:**
- `link_prim`: `Usd.Prim` — The link's root USD prim.
- `name`: `str` — The body's name, prefixed with `prefix`.
- `link_to_world`: `Gf.Matrix4d` — The body frame's transform relative to the stage's world frame; any scale it leaves out stays in the shapes.
- `excluded_prim_paths`: `frozenset[Sdf.Path]` = `frozenset()` — The prims below `link_prim` whose subtrees are other bodies, so their shapes are left out.

**Returns:** `Body` — The created body, not yet added to a world.

**Implementation Details:**
- Key calls: `self._parse_inertial`, `Body`, `PrefixedName`, `ShapeCollection`, `self._shapes_in_subtree`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:699 (USDStageParser._create_free_body)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:1138 (USDParser._create_joint_link_body)`

#### `USDStageParser._create_free_body`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L684-L704`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L684-L704) (21 LOC)

```python
def _create_free_body(self, *, prim: Usd.Prim, name: str, excluded_prim_paths: frozenset[Sdf.Path]=frozenset()) -> Body
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `prim`: `Usd.Prim` — The root prim of an object the stage connects to nothing.
- `name`: `str` — The body's name, prefixed with `prefix`.
- `excluded_prim_paths`: `frozenset[Sdf.Path]` = `frozenset()` — The prims below `prim` whose subtrees are other bodies, so their shapes are left out.

**Returns:** `Body` — The object's body, whose frame is the prim's pose without its scale, not yet added to a world.

**Implementation Details:**
- Key calls: `self._create_link_body`, `self._pose_in_world`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:1129 (USDParser._parse_jointless_stage)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:1245 (USDComponentParser._create_components)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:1297 (USDComponentParser._create_joint_link_body)`

#### `USDStageParser._add_free_body`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L706-L726`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L706-L726) (21 LOC)

```python
def _add_free_body(self, *, world: World, prim: Usd.Prim, body: Body) -> None
```

**Explanation:** Adds a body from `_create_free_body` to `world`, attached to its root by a
`semantic_digital_twin.world_description.connections.Connection6DoF` at
the prim's pose. Must be called inside `world`'s modification context.

**Parameters:**
- `world`: `World` — The world, whose root body's frame is the stage's world frame.
- `prim`: `Usd.Prim` — The prim `body` was created from.
- `body`: `Body` — The body to add.

**Returns:** `None`

**Implementation Details:**
- Key calls: `HomogeneousTransformationMatrix`, `np.array`, `self._pose_in_world`, `world.add_connection`, `Connection6DoF.create_with_dofs`, `self._attach_semantic_labels`, `world.add_body`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:1134 (USDParser._parse_jointless_stage)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:1227 (USDComponentParser.create_world)`

#### `USDStageParser._shapes_in_subtree`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L728-L754`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L728-L754) (27 LOC)

```python
def _shapes_in_subtree(self, *, link_prim: Usd.Prim, link_to_world: Gf.Matrix4d, excluded_prim_paths: frozenset[Sdf.Path]=frozenset()) -> list[Shape]
```

**Explanation:** Traverses a USD link prim subtree with `Usd.PrimRange(link_prim, Usd.TraverseInstanceProxies())` (handling instanceable prims), pruning any subtrees in `excluded_prim_paths`, and collecting non-`None` `Shape`s returned by `_create_shape`.

**Contract (Docstring):** Creates the Shape for every mesh/primitive prim in a link's subtree, inside
instances of instanceable prims too.

**Parameters:**
- `link_prim`: `Usd.Prim` — The root of the subtree to search for shapes.
- `link_to_world`: `Gf.Matrix4d` — The transform, relative to the stage's world frame, of the frame the shapes are positioned relative to.
- `excluded_prim_paths`: `frozenset[Sdf.Path]` = `frozenset()` — The prims whose subtrees are left out.

**Returns:** `list[Shape]` — The created shapes.

**Implementation Details:**
- Key calls: `prim.GetPath`, `prim_range.PruneChildren`, `self._create_shape`, `shapes.append`, `iter`, `Usd.PrimRange`, `Usd.TraverseInstanceProxies`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:668 (USDStageParser._create_link_body)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:1116 (USDParser._parse_jointless_stage)`

#### `USDStageParser._create_shape`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L756-L781`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L756-L781) (26 LOC)

```python
def _create_shape(self, *, prim: Usd.Prim, link_to_world: Gf.Matrix4d) -> Shape | None
```

**Explanation:** Dispatches a USD prim to `USDGeomPrimType(prim.GetTypeName()).create_shape(prim, link_to_world)`, returning `None` for non-geometric prims (`Xform`, shaders, cameras) and raising `UnsupportedUSDGeometryTypeError` if the prim is a `UsdGeom.Gprim` of an unsupported type.

**Contract (Docstring):** Creates the Shape a mesh/primitive prim describes. A prim that is no renderable
geometric primitive (an `Xform`, a camera, a shader, ...) is skipped.

**Parameters:**
- `prim`: `Usd.Prim` — The prim to create a shape for.
- `link_to_world`: `Gf.Matrix4d` — The enclosing link's local-to-world transform.

**Returns:** `Shape | None` — The created shape, or `None` if `prim` is not shape geometry.

**Implementation Details:**
- Key calls: `geom_type.create_shape`, `USDGeomPrimType`, `prim.IsA`, `UnsupportedUSDGeometryTypeError`, `str`, `prim.GetPath`, `list`, `prim.GetTypeName`
- Raises: `UnsupportedUSDGeometryTypeError` (If `prim` is a renderable geometric primitive of a type this parser does not build a Shape for.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:751 (USDStageParser._shapes_in_subtree)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:1431 (USDComponentParser._scene_content)`

#### `USDStageParser._describe_joint`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L785-L889`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L785-L889) (105 LOC)

```python
def _describe_joint(self, *, joint_prim: Usd.Prim, root_body: Body, link_bodies: dict[str, Body]) -> ConnectionSpecificationWithEndpoints
```

**Explanation:** Validates and converts a `UsdPhysics.Joint` prim into a `ConnectionSpecificationWithEndpoints` without mutating the `World`. It resolves `body0` (defaulting to `root_body`) and required `body1` (raising `USDPhysicsJointMissingChildBodyError`), computes `parent_T_connection` and `connection_T_child = child_T_connection.inverse()`, swaps inverted `lower > upper` limits on mirrored parts, and builds fixed or 1-DoF screw specifications.

**Contract (Docstring):** Validates and specifies the joint one physics joint prim states, without
touching a world - a World left partway through a failed modification is
unusable, so every joint is described before any world modification begins.

**Parameters:**
- `joint_prim`: `Usd.Prim` — The USD physics joint prim (a Fixed/Revolute/PrismaticJoint).
- `root_body`: `Body` — The world's root body, used as the connection's parent if the joint's `body0` relationship has no target.
- `link_bodies`: `dict[str, Body]` — The link Bodies created so far, by stage path - extended in place as new links are resolved.

**Returns:** `ConnectionSpecificationWithEndpoints` — The specification of the joint.

**Implementation Details:**
- Key calls: `ConnectionSpecificationWithEndpoints`, `specification_type`, `usd_joint_type.create_screw_axis`, `DegreeOfFreedomLimits.from_position_range_and_speed`, `math.radians`, `axis_joint.GetUpperLimitAttr().Get`, `axis_joint.GetUpperLimitAttr`, `axis_joint.GetLowerLimitAttr().Get`, `axis_joint.GetLowerLimitAttr`, `USDAxis(axis_joint.GetAxisAttr().Get()).vector` (+15 more)
- Raises: `USDPhysicsJointMissingChildBodyError` (If the joint's `body1` relationship has no target.); `UnsupportedUSDPhysicsJointTypeError` (If the joint's type has no Connection counterpart.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:1092 (USDParser._parse_joint_graph)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:1281 (USDComponentParser._describe_component_joints)`

#### `USDStageParser._resolve_link_body`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L891-L908`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L891-L908) (18 LOC)

```python
def _resolve_link_body(self, *, link_bodies: dict[str, Body], prim_path: Sdf.Path) -> Body
```

**Explanation:** Resolves a USD prim path to its link Body, creating (and caching in
`link_bodies`) the Body on first use.

**Parameters:**
- `link_bodies`: `dict[str, Body]` — The link Bodies created so far, by stage path - extended in place if `prim_path` has not been resolved yet.
- `prim_path`: `Sdf.Path` — The stage path a joint's `body0`/`body1` relationship targets.

**Returns:** `Body` — The resolved link Body.

**Implementation Details:**
- Key calls: `self._create_joint_link_body`, `str`, `prim.GetPath`, `self._link_prim`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:827 (USDStageParser._describe_joint)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:831 (USDStageParser._describe_joint)`

#### `USDStageParser._link_prim`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L910-L921`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L910-L921) (12 LOC)

```python
def _link_prim(self, *, prim_path: Sdf.Path) -> Usd.Prim
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `prim_path`: `Sdf.Path` — The stage path a joint's `body0`/`body1` relationship targets.

**Returns:** `Usd.Prim` — The root prim of the link the path names.

**Implementation Details:**
- Key calls: `prim.GetTypeName`, `prim.GetParent`, `self.stage.GetPrimAtPath`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:904 (USDStageParser._resolve_link_body)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:1395 (USDComponentParser._link_paths)`

#### `USDStageParser._add_jointed_links`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L923-L940`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L923-L940) (18 LOC)

```python
def _add_jointed_links(self, *, world: World, jointed_links: USDJointedLinks) -> None
```

**Explanation:** Adds the link bodies of `jointed_links`, with their semantic labels, and
their connections to `world`. Must be called inside `world`'s modification
context.

**Parameters:**
- `world`: `World` — The world to add to.
- `jointed_links`: `USDJointedLinks` — The links and connections to add.

**Returns:** `None`

**Implementation Details:**
- Key calls: `connection.connect`, `jointed_links.link_bodies.items`, `world.add_body`, `self._attach_semantic_labels`, `self.stage.GetPrimAtPath`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:1102 (USDParser._parse_joint_graph)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:1230 (USDComponentParser.create_world)`

#### `USDStageParser._create_joint_link_body`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L943-L947`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L943-L947) (5 LOC)

```python
@abstractmethod
def _create_joint_link_body(self, *, prim: Usd.Prim) -> Body
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `prim`: `Usd.Prim` — The root prim of a link a physics joint connects.

**Returns:** `Body` — The link's body, not yet added to a world.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.adapters.usd.parser.USDParser._create_joint_link_body`, `semantic_digital_twin.adapters.usd.parser.USDComponentParser._create_joint_link_body`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:907 (USDStageParser._resolve_link_body)`

#### `USDStageParser._parse_inertial`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L952-L991`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L952-L991) (40 LOC)

```python
@staticmethod
def _parse_inertial(*, link_prim: Usd.Prim, body: Body) -> Inertial | None
```

**Explanation:** Reads `UsdPhysics.MassAPI` from `link_prim` (returning `None` if not applied or mass is non-positive), combines `diagonalInertia` and `principalAxes` quaternion into an `InertiaTensor.from_principal_moments_and_axes`, and returns `Inertial` referenced to `body`.

**Contract (Docstring):** Parses a link prim's `pxr.UsdPhysics.MassAPI` inertial properties.

**Parameters:**
- `link_prim`: `Usd.Prim` — The link's root USD prim.
- `body`: `Body` — The body the properties belong to, used as their reference frame.

**Returns:** `Inertial | None` — The inertial properties, or `None` if `UsdPhysics.MassAPI` is not applied to the prim.

**Implementation Details:**
- Key calls: `Inertial`, `Point3`, `InertiaTensor.from_principal_moments_and_axes`, `PrincipalAxes.from_rotation_matrix`, `RotationMatrix`, `axes_rotation.to_np`, `_usd_pose_to_transform`, `Gf.Vec3d`, `Gf.Quatf`, `PrincipalMoments.from_values` (+10 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:679 (USDStageParser._create_link_body)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_usd.py:568 (test_parse_inertial_reads_mass_api_properties)`, `test/semantic_digital_twin_test/test_adapters/test_usd.py:582 (test_parse_inertial_is_none_without_mass_api)`

#### `USDStageParser._attach_root_semantic_labels`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L995-L1005`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L995-L1005) (11 LOC)

```python
def _attach_root_semantic_labels(self, *, world: World) -> None
```

**Explanation:** Attaches the semantic labels of `_root_prim`, if there is one, to the root
body of `world`. Must be called inside `world`'s modification context.

**Parameters:**
- `world`: `World` — The world whose root body was created for `_root_prim`.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._attach_semantic_labels`, `self._root_prim`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:1101 (USDParser._parse_joint_graph)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:1124 (USDParser._parse_jointless_stage)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:1225 (USDComponentParser.create_world)`

#### `USDStageParser._attach_semantic_labels`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L1008-L1023`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L1008-L1023) (16 LOC)

```python
@staticmethod
def _attach_semantic_labels(*, world: World, prim: Usd.Prim, body: Body) -> None
```

**Explanation:** Attaches a `USDSemanticLabels` annotation to `body` for every
`UsdSemantics.LabelsAPI` taxonomy directly authored on `prim`, if any.

Must be called inside `world`'s modification context, alongside adding
`body` itself.

**Parameters:**
- `world`: `World` — The world to add the annotation to.
- `prim`: `Usd.Prim` — The USD prim `body` was built from.
- `body`: `Body` — The already-added body the annotation's root is.

**Returns:** `None`

**Implementation Details:**
- Key calls: `USDStageParser._read_semantic_labels(prim=prim).items`, `USDStageParser._read_semantic_labels`, `world.add_semantic_annotation`, `USDSemanticLabels`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:717 (USDStageParser._add_free_body)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:936 (USDStageParser._add_jointed_links)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:1005 (USDStageParser._attach_root_semantic_labels)`

#### `USDStageParser._read_semantic_labels`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L1026-L1046`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L1026-L1046) (21 LOC)

```python
@staticmethod
def _read_semantic_labels(*, prim: Usd.Prim) -> dict[str, list[str]]
```

**Explanation:** Reads every `UsdSemantics.LabelsAPI` taxonomy directly authored on a prim.

Only labels authored directly on `prim` are read, the same way
`_parse_inertial` only reads a link's own `UsdPhysics.MassAPI` - not
the taxonomies USD's inheritance semantics would additionally consider
accumulated from an ancestor prim.

**Parameters:**
- `prim`: `Usd.Prim` — The prim to read semantic labels from.

**Returns:** `dict[str, list[str]]` — A mapping of taxonomy to the labels authored under it, empty if `usd-core` predates `UsdSemantics` or the prim has none.

**Implementation Details:**
- Key calls: `list`, `UsdSemantics.LabelsAPI.Get(prim, taxonomy).GetLabelsAttr().Get`, `UsdSemantics.LabelsAPI.Get(prim, taxonomy).GetLabelsAttr`, `UsdSemantics.LabelsAPI.Get`, `UsdSemantics.LabelsAPI.GetDirectTaxonomies`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:1020 (USDStageParser._attach_semantic_labels)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_usd.py:603 (test_read_semantic_labels_reads_every_taxonomy)`, `test/semantic_digital_twin_test/test_adapters/test_usd.py:615 (test_read_semantic_labels_is_empty_without_any_applied)`

### Class `USDParser`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L1050-L1142`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L1050-L1142) | **Bases:** `USDStageParser` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 6 test

Parses a USD stage of one asset into a world: its rigid links are the prims its
`pxr.UsdPhysics.Joint` prims connect, not its `Xform` hierarchy, and each
link must be the `body1` of exactly one joint. A stage without physics joints
becomes one body holding every shape under its root.

#### `USDParser.create_world`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L1060-L1074`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L1060-L1074) (15 LOC)

```python
def create_world(self) -> World
```

**Explanation:** Differs from
`semantic_digital_twin.world_source.WorldSource.create_world` in the
joints it rejects.

**Returns:** `World` — The created world.

**Implementation Details:**
- Key calls: `self._parse_joint_graph`, `self._parse_jointless_stage`, `self._physics_joint_prims`
- Raises: `USDPhysicsJointMissingChildBodyError` (If a physics joint's `body1` relationship has no target.); `UnsupportedUSDPhysicsJointTypeError` (If the stage contains a physics joint of a type this parser does not build a Connection for.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.world_source.WorldSource.create_world) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `semantic_digital_twin.world_source.WorldSource.create_world`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_usd.py:70 (parse)`

#### `USDParser._parse_joint_graph`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L1076-L1103`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L1076-L1103) (28 LOC)

```python
def _parse_joint_graph(self, joint_prims: list[Usd.Prim]) -> World
```

**Explanation:** Constructs a `World` for a USD stage containing physics joints by creating the root body, describing all joints into `USDJointedLinks` before mutating the world, and then attaching root semantic labels and jointed links inside `world.modify_world()`.

**Contract (Docstring):** Builds the world for a stage with physics joints.

The joint graph's own root (a joint's unset `body0`, the USD convention for
"the stage's own frame") becomes a Body named after `_root_prim`, or a
synthetic one if that is ambiguous - unlike a joint's `body1`, which always
names a specific link, an unset `body0` never depended on the stage having an
identifiable root prim in the first place, so there is nothing to name it after.

**Parameters:**
- `joint_prims`: `list[Usd.Prim]` — Every `UsdPhysics.Joint` prim in the stage.

**Returns:** `World` — The parsed world.

**Implementation Details:**
- Key calls: `world.modify_world`, `self._attach_root_semantic_labels`, `self._add_jointed_links`, `USDJointedLinks`, `self._describe_joint`, `self._create_world_with_root_body`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:1074 (USDParser.create_world)`

#### `USDParser._parse_jointless_stage`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L1105-L1135`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L1105-L1135) (31 LOC)

```python
def _parse_jointless_stage(self) -> World
```

**Explanation:** Constructs a `World` for a USD stage with no `UsdPhysics.Joint` prims: if `_root_prim()` exists, it attaches all subtree shapes directly to `world.root`; otherwise it creates a free body (`_create_free_body` / `_add_free_body`) for each top-level prim under a synthetic root.

**Contract (Docstring):** Builds the world for a stage with no physics joints at all: a single body for
its root prim (see `_root_prim`), or, without one, a synthetic root with
every top-level prim attached at its pose as its own free body.

**Returns:** `World` — The parsed world.

**Implementation Details:**
- Key calls: `world.modify_world`, `zip`, `self._add_free_body`, `self._create_free_body`, `prim.GetName`, `self._top_level_prims`, `self._shapes_in_subtree`, `self._local_to_world`, `ShapeCollection`, `shape_collection.transform_all_shapes_to_own_frame` (+3 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:1073 (USDParser.create_world)`

#### `USDParser._create_joint_link_body`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L1137-L1142`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L1137-L1142) (6 LOC)

```python
def _create_joint_link_body(self, *, prim: Usd.Prim) -> Body
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `prim`: `Usd.Prim` — The root prim of a link a physics joint connects.

**Returns:** `Body` — The link's body, not yet added to a world.

**Implementation Details:**
- Key calls: `self._create_link_body`, `prim.GetName`, `self._local_to_world`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.usd.parser.USDStageParser._create_joint_link_body) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.usd.parser.USDStageParser._create_joint_link_body`

### Class `USDSceneContent`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L1146-L1160`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L1146-L1160) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 0 test

What a USD scene holds below its root prim, split at its components.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `component_prims` | `list[Usd.Prim]` | `field(default_factory=list)` | Every prim of kind `component` below the root, none of them inside another. |
| `root_shapes` | `list[Shape]` | `field(default_factory=list)` | The shapes of the geometry outside every component, positioned relative to the stage's world frame. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `USDComponent`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L1164-L1182`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L1164-L1182) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 6 prod, 0 test

A component of a USD scene, with the physics joints inside it and its body.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `prim` | `Usd.Prim` | *(required)* | The component's prim. |
| `joint_prims` | `list[Usd.Prim]` | *(required)* | The physics joint prims inside the component. |
| `body` | `Body` | *(required)* | The component's body, without the geometry of the links its joints connect. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `USDComponentParser`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L1186-L1434`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L1186-L1434) | **Bases:** `USDStageParser` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 2 test

Parses a USD scene into one body per prim of kind `component` (a placed asset
such as a chair), named after its path below the root prim and attached to the
root as authored, even where the model hierarchy above it is invalid. The physics
joints inside a component connect its links to it, as `USDParser` connects
the links of an asset to its root. Geometry outside every component belongs to the
root body.

#### `USDComponentParser.create_world`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L1196-L1231`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L1196-L1231) (36 LOC)

```python
def create_world(self) -> World
```

**Explanation:** Parses a multi-component USD scene into a `World`, building all root shapes, component free bodies, and intra-component physics joints before entering `world.modify_world()` so failed validations never leave a half-built world. Enforces strict component isolation and unscaled articulated link invariants.

**Contract (Docstring):** Differs from
`semantic_digital_twin.world_source.WorldSource.create_world` in the
stages it rejects.

**Returns:** `World` — The created world.

**Implementation Details:**
- Key calls: `world.modify_world`, `self._attach_root_semantic_labels`, `self._add_free_body`, `self._add_jointed_links`, `self._describe_component_joints`, `self._create_components`, `ShapeCollection`, `self._scene_content`, `self._scene_root`, `self._create_world_with_root_body`
- Raises: `ScaledArticulatedUSDComponentError` (If a link a physics joint inside a component connects is scaled.); `USDJointChildIsComponentError` (If a physics joint's `body1` is its own component.); `USDJointLinkOutsideComponentError` (If a physics joint inside a component connects a link outside it.); `USDPhysicsJointMissingChildBodyError` (If a physics joint's `body1` relationship has no target.); `UnreadUSDPhysicsJointsError` (If the stage contains physics joints outside every component.); `UnsupportedUSDPhysicsJointTypeError` (If a component contains a physics joint of a type this parser does not build a Connection for.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.world_source.WorldSource.create_world) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `semantic_digital_twin.world_source.WorldSource.create_world`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_usd.py:248 (parse_components)`

#### `USDComponentParser._create_components`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L1233-L1254`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L1233-L1254) (22 LOC)

```python
def _create_components(self, *, component_prims: list[Usd.Prim]) -> list[USDComponent]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `component_prims`: `list[Usd.Prim]` — The components of the scene, none inside another.

**Returns:** `list[USDComponent]` — Each component with its joints and its body.

**Implementation Details:**
- Key calls: `component_prim.GetPath`, `self._create_free_body`, `self._name_below_scene_root`, `self._linked_prim_paths`, `components.append`, `USDComponent`, `self._joints_by_component`
- Raises: `UnreadUSDPhysicsJointsError` (If a physics joint is inside no component.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:1222 (USDComponentParser.create_world)`

#### `USDComponentParser._describe_component_joints`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L1256-L1294`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L1256-L1294) (39 LOC)

```python
def _describe_component_joints(self, *, components: list[USDComponent]) -> USDJointedLinks
```

**Explanation:** Validates and describes all physics joints inside each `USDComponent` via `_validate_joint_inside_component` and `_describe_joint` (using each component's body as the joint's default `root_body`), returning `USDJointedLinks` excluding the component root bodies themselves.

**Parameters:**
- `components`: `list[USDComponent]` — The components of the scene.

**Returns:** `USDJointedLinks` — The links the physics joints inside the components connect and the connections the joints describe. A joint attached to its component, or to nothing, attaches its link to the component's body.

**Implementation Details:**
- Key calls: `USDJointedLinks`, `bodies_by_path.items`, `self._validate_joint_inside_component`, `connections.append`, `self._describe_joint`, `str`, `component.prim.GetPath`
- Raises: `ScaledArticulatedUSDComponentError` (If a link a joint connects is scaled.); `USDJointChildIsComponentError` (If a joint's `body1` is its component.); `USDJointLinkOutsideComponentError` (If a joint connects a link outside its component.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:1223 (USDComponentParser.create_world)`

#### `USDComponentParser._create_joint_link_body`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L1296-L1299`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L1296-L1299) (4 LOC)

```python
def _create_joint_link_body(self, *, prim: Usd.Prim) -> Body
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `prim`: `Usd.Prim` — The root prim of a link a physics joint connects.

**Returns:** `Body` — The link's body, not yet added to a world.

**Implementation Details:**
- Key calls: `self._create_free_body`, `self._name_below_scene_root`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.adapters.usd.parser.USDStageParser._create_joint_link_body) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.adapters.usd.parser.USDStageParser._create_joint_link_body`

#### `USDComponentParser._scene_root`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L1301-L1307`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L1301-L1307) (7 LOC)

```python
def _scene_root(self) -> Usd.Prim
```

**Explanation:** Implementation defined in source.

**Returns:** `Usd.Prim` — The prim whose subtree is the scene: the root prim, or the stage's pseudo-root if there is none.

**Implementation Details:**
- Key calls: `self.stage.GetPseudoRoot`, `self._root_prim`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:1218 (USDComponentParser.create_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:1315 (USDComponentParser._name_below_scene_root)`

#### `USDComponentParser._name_below_scene_root`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L1309-L1315`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L1309-L1315) (7 LOC)

```python
def _name_below_scene_root(self, *, prim: Usd.Prim) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `prim`: `Usd.Prim` — A prim of the scene.

**Returns:** `str` — The prim's path below `_scene_root`, which tells apart the many instances a scene places of one asset.

**Implementation Details:**
- Key calls: `str`, `prim.GetPath().MakeRelativePath`, `prim.GetPath`, `self._scene_root().GetPath`, `self._scene_root`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:1247 (USDComponentParser._create_components)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:1298 (USDComponentParser._create_joint_link_body)`

#### `USDComponentParser._joints_by_component`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L1317-L1344`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L1317-L1344) (28 LOC)

```python
def _joints_by_component(self, *, component_prims: list[Usd.Prim]) -> dict[Sdf.Path, list[Usd.Prim]]
```

**Explanation:** Groups all `UsdPhysics.Joint` prims in the stage by their enclosing component prim path prefix, raising `UnreadUSDPhysicsJointsError` if any physics joint lies outside all declared components.

**Parameters:**
- `component_prims`: `list[Usd.Prim]` — The components of the scene, none inside another.

**Returns:** `dict[Sdf.Path, list[Usd.Prim]]` — The physics joint prims inside each component, by its path.

**Implementation Details:**
- Key calls: `UnreadUSDPhysicsJointsError`, `self._physics_joint_prims`, `joint_prim.GetPath`, `joint_path.HasPrefix`, `unread_joint_paths.append`, `str`, `joints_by_component[component_paths[0]].append`, `component_prim.GetPath`
- Raises: `UnreadUSDPhysicsJointsError` (If a physics joint is inside no component.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:1241 (USDComponentParser._create_components)`

#### `USDComponentParser._validate_joint_inside_component`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L1346-L1387`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L1346-L1387) (42 LOC)

```python
def _validate_joint_inside_component(self, *, component: USDComponent, joint_prim: Usd.Prim) -> None
```

**Explanation:** Validates that a physics joint inside `component` does not target the component itself as `body1` (`USDJointChildIsComponentError`), that all referenced links lie inside the component subtree (`USDJointLinkOutsideComponentError`), and that none of the articulated links have non-unit scale (`ScaledArticulatedUSDComponentError`).

**Parameters:**
- `component`: `USDComponent` — A component of the scene.
- `joint_prim`: `Usd.Prim` — A physics joint prim inside the component.

**Returns:** `None`

**Implementation Details:**
- Key calls: `link_path.HasPrefix`, `USDJointLinkOutsideComponentError`, `str`, `joint_prim.GetPath`, `self._local_to_world`, `self.stage.GetPrimAtPath`, `np.allclose`, `Gf.Transform(link_to_world).GetScale`, `Gf.Transform`, `ScaledArticulatedUSDComponentError` (+6 more)
- Raises: `ScaledArticulatedUSDComponentError` (If a link the joint connects is scaled; an unset `body0` is the component.); `USDJointChildIsComponentError` (If the joint's `body1` is the component.); `USDJointLinkOutsideComponentError` (If the joint connects a link outside the component.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:1277 (USDComponentParser._describe_component_joints)`

#### `USDComponentParser._link_paths`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L1389-L1397`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L1389-L1397) (9 LOC)

```python
def _link_paths(self, *, relationship: Usd.Relationship) -> list[Sdf.Path]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `relationship`: `Usd.Relationship` — A physics joint's `body0` or `body1` relationship.

**Returns:** `list[Sdf.Path]` — The paths of the root prims of the links it targets.

**Implementation Details:**
- Key calls: `self._link_prim(prim_path=target).GetPath`, `self._link_prim`, `relationship.GetTargets`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:1361 (USDComponentParser._validate_joint_inside_component)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:1368 (USDComponentParser._validate_joint_inside_component)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:1411 (USDComponentParser._linked_prim_paths)`

#### `USDComponentParser._linked_prim_paths`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L1399-L1412`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L1399-L1412) (14 LOC)

```python
def _linked_prim_paths(self, *, joint_prims: list[Usd.Prim]) -> frozenset[Sdf.Path]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `joint_prims`: `list[Usd.Prim]` — Physics joint prims.

**Returns:** `frozenset[Sdf.Path]` — The paths of the root prims of the links the joints connect.

**Implementation Details:**
- Key calls: `frozenset`, `UsdPhysics.Joint(joint_prim).GetBody0Rel`, `UsdPhysics.Joint`, `UsdPhysics.Joint(joint_prim).GetBody1Rel`, `self._link_paths`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:1248 (USDComponentParser._create_components)`

#### `USDComponentParser._scene_content`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:L1414-L1434`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py#L1414-L1434) (21 LOC)

```python
def _scene_content(self, *, scene_root: Usd.Prim) -> USDSceneContent
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `scene_root`: `Usd.Prim` — The prim whose subtree is the scene.

**Returns:** `USDSceneContent` — The components below `scene_root`, inside instances of instanceable prims too, and the shapes outside them.

**Implementation Details:**
- Key calls: `Usd.ModelAPI(prim).IsKind`, `Usd.ModelAPI`, `content.component_prims.append`, `prim_range.PruneChildren`, `self._create_shape`, `content.root_shapes.append`, `iter`, `Usd.PrimRange`, `Usd.TraverseInstanceProxies`, `Gf.Matrix4d` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:1218 (USDComponentParser.create_world)`
