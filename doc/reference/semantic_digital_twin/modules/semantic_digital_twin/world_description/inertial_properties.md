[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.world_description.inertial_properties`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py) (293 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 6 classes, 0 top-level functions, 22 total functions/methods (19 active, 2 test-only, 1 unreferenced)

## Overview

Represents rigid-body inertial properties (`Inertial`, `InertiaTensor`, `PrincipalMoments`, `PrincipalAxes`, `NPMatrix3x3`, `NPVector3`) with symmetry/positivity validation and parallel-axis/frame-conversion math.

> **Module docstring:** Mass, center of mass and inertia tensor of a body, with the matrices and vectors they
are built from.

## Contents

- **Classes:** [`NPMatrix3x3`](#class-npmatrix3x3) (4 methods), [`NPVector3`](#class-npvector3) (6 methods), [`PrincipalMoments`](#class-principalmoments) (2 methods), [`PrincipalAxes`](#class-principalaxes) (4 methods), [`InertiaTensor`](#class-inertiatensor) (5 methods), [`Inertial`](#class-inertial) (1 methods)

## Classes

### Class `NPMatrix3x3`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py:L23-L48`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py#L23-L48) | **Bases:** `SubclassJSONSerializer` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 2 test

A 3x3 matrix of numbers.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `data` | `NDArray` | *(required)* | The elements of the matrix. |

#### `NPMatrix3x3.__post_init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py:L33-L38`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py#L33-L38) (6 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Runs post-initialization validation and derived-state setup after dataclass construction.

**Returns:** `None`

**Implementation Details:**
- Key calls: `ArrayShapeError`
- Raises: `ArrayShapeError` (If the data is not a 3x3 matrix.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.world_description.inertial_properties.PrincipalAxes.__post_init__`, `semantic_digital_twin.world_description.inertial_properties.InertiaTensor.__post_init__`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py:131 (PrincipalAxes.__post_init__)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py:174 (InertiaTensor.__post_init__)`

#### `NPMatrix3x3.__matmul__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py:L40-L41`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py#L40-L41) (2 LOC)

```python
def __matmul__(self, other: GenericMatrix3x3Type) -> GenericMatrix3x3Type
```

**Explanation:** Implements matrix multiplication (`@`) between two 3x3 inertial matrices, returning a new `NPMatrix3x3(data=self.data @ other.data)`.

**Parameters:**
- `other`: `GenericMatrix3x3Type`

**Returns:** `GenericMatrix3x3Type`

**Implementation Details:**
- Key calls: `NPMatrix3x3`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `NPMatrix3x3.to_json`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py:L43-L44`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py#L43-L44) (2 LOC)

```python
def to_json(self, **kwargs) -> dict[str, Any]
```

**Explanation:** Serializes this instance into a JSON-compatible dictionary representation.

**Parameters:**
- `**kwargs` — Keyword arguments to hand on to the `to_json` calls for the values this object holds.

**Returns:** `dict[str, Any]` — The JSON dict

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().to_json`, `super`, `self.data.tolist`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.SubclassJSONSerializer.to_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer.to_json`

#### `NPMatrix3x3._from_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py:L47-L48`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py#L47-L48) (2 LOC)

```python
@classmethod
def _from_json(cls, *, data: dict[str, Any], **kwargs) -> Self
```

**Explanation (Inherited from `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`):** Create an instance from a json dict.

This method is called from the from_json method after the correct subclass is
determined and should be overwritten by the subclass.

Deserializes and reconstructs an instance from a JSON dictionary payload.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON dict
- `**kwargs` — Additional keyword arguments to pass to the constructor of the subclass.

**Returns:** `Self` — The deserialized object

**Implementation Details:**
- Key calls: `cls`, `np.array`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.SubclassJSONSerializer._from_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`

### Class `NPVector3`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py:L55-L96`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py#L55-L96) | **Bases:** `SubclassJSONSerializer` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 2 test

A vector of three numbers.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `data` | `NDArray` | *(required)* | The elements of the vector. |

#### `NPVector3.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py:L65-L70`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py#L65-L70) (6 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Runs post-initialization validation and derived-state setup after dataclass construction.

**Returns:** `None`

**Implementation Details:**
- Key calls: `ArrayShapeError`
- Raises: `ArrayShapeError` (If the data is not a vector of three.)

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.world_description.inertial_properties.PrincipalMoments.__post_init__`

#### `NPVector3.from_values`

- **Kind:** `classmethod` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py:L73-L77`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py#L73-L77) (5 LOC)

```python
@classmethod
def from_values(cls, x: float, y: float, z: float) -> Self
```

**Explanation:** Construct from scalar components (x, y, z).

**Parameters:**
- `x`: `float`
- `y`: `float`
- `z`: `float`

**Returns:** `Self` — Returns `cls(data=np.array([x, y, z]))`.

**Implementation Details:**
- Key calls: `cls`, `np.array`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.world_description.inertial_properties.PrincipalMoments.from_values`

#### `NPVector3.to_values`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py:L79-L83`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py#L79-L83) (5 LOC)

```python
def to_values(self) -> tuple[float, float, float]
```

**Explanation:** Return the tuple (x,y,z)

**Returns:** `tuple[float, float, float]` — Returns `(self.data[0], self.data[1], self.data[2])`.

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/semantic_digital_twin_test/test_adapters/test_urdf.py:294 (test_declared_link_inertial_is_imported)`, `test/semantic_digital_twin_test/test_inertial/test_inertial.py:112 (TestComponentsAndAssembly.test_inertia_tensor_properties)`

#### `NPVector3.as_matrix`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py:L85-L89`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py#L85-L89) (5 LOC)

```python
def as_matrix(self) -> NPMatrix3x3
```

**Explanation:** Return a 3x3 matrix with the vector on the diagonal.

**Returns:** `NPMatrix3x3` — Returns `NPMatrix3x3(data=np.diag(self.data))`.

**Implementation Details:**
- Key calls: `NPMatrix3x3`, `np.diag`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 4, tests: 13)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py:229 (InertiaTensor.from_principal_moments_and_axes)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_mujoco_video_recording.py:76 (test_overview_camera_pose_looks_at_the_bounding_box_center)`, `test/semantic_digital_twin_test/test_adapters/test_urdf.py:375 (test_joint_rotates_about_its_declared_axis)`, `test/semantic_digital_twin_test/test_connections/test_connections.py:757 (_expected_screw_axis_transform)`, `test/semantic_digital_twin_test/test_inertial/test_inertial.py:68 (<module>)`, `test/semantic_digital_twin_test/test_inertial/test_inertial.py:64 (<module>)` (+8 more)

#### `NPVector3.to_json`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py:L91-L92`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py#L91-L92) (2 LOC)

```python
def to_json(self, **kwargs) -> dict[str, Any]
```

**Explanation:** Serializes this instance into a JSON-compatible dictionary representation.

**Parameters:**
- `**kwargs` — Keyword arguments to hand on to the `to_json` calls for the values this object holds.

**Returns:** `dict[str, Any]` — The JSON dict

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().to_json`, `super`, `self.data.tolist`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.SubclassJSONSerializer.to_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer.to_json`

#### `NPVector3._from_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py:L95-L96`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py#L95-L96) (2 LOC)

```python
@classmethod
def _from_json(cls, *, data: dict[str, Any]) -> Self
```

**Explanation (Inherited from `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`):** Create an instance from a json dict.

This method is called from the from_json method after the correct subclass is
determined and should be overwritten by the subclass.

Deserializes and reconstructs an instance from a JSON dictionary payload.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON dict

**Returns:** `Self` — The deserialized object

**Implementation Details:**
- Key calls: `cls`, `np.array`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.SubclassJSONSerializer._from_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`

### Class `PrincipalMoments`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py:L100-L117`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py#L100-L117) | **Bases:** `NPVector3` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 7 prod, 3 test

Represents the three principal moments of inertia (I1, I2, I3) about the principal
axes of the body.

A principal moment is the eigenvalue of the inertia tensor corresponding to a
principal axis.

#### `PrincipalMoments.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py:L109-L110`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py#L109-L110) (2 LOC)

```python
def __post_init__(self)
```

**Explanation:** Runs post-initialization validation and derived-state setup after dataclass construction.

**Implementation Details:**
- Key calls: `np.all`
- Raises: `ArrayShapeError` (If the data is not a vector of three.)

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.world_description.inertial_properties.NPVector3.__post_init__`

#### `PrincipalMoments.from_values`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py:L113-L117`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py#L113-L117) (5 LOC)

```python
@classmethod
def from_values(cls, i1: float, i2: float, i3: float) -> Self
```

**Explanation:** Construct from scalar components (I1, I2, I3).

**Parameters:**
- `i1`: `float`
- `i2`: `float`
- `i3`: `float`

**Returns:** `Self` — Returns `cls(data=np.array([i1, i2, i3]))`.

**Implementation Details:**
- Key calls: `cls`, `np.array`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 2)
- Overrides: `semantic_digital_twin.world_description.inertial_properties.NPVector3.from_values`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py:372 (MJCFParser.parse_inertial)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:973 (USDStageParser._parse_inertial)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py:250 (InertiaTensor.to_principal_moments_and_axes)`
- Test references: `test/semantic_digital_twin_test/test_inertial/test_inertial.py:76 (TestComponentsAndAssembly.test_principal_moments_properties)`, `test/semantic_digital_twin_test/test_inertial/test_inertial.py:99 (TestComponentsAndAssembly.test_inertia_tensor_properties)`

### Class `PrincipalAxes`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py:L121-L154`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py#L121-L154) | **Bases:** `NPMatrix3x3` | **Decorators:** `@dataclass` | **Class references:** 7 prod, 4 test

The principal axes of the inertia tensor is a 3x3 matrix where each column is a
principal axis.

A principal axis is an eigenvector of the inertia tensor corresponding to a
principal moment of inertia.

#### `PrincipalAxes.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py:L130-L137`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py#L130-L137) (8 LOC)

```python
def __post_init__(self)
```

**Explanation:** Runs post-initialization validation and derived-state setup after dataclass construction.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `np.isclose`, `np.linalg.det`, `np.allclose`, `np.eye`, `super().__post_init__`, `super`
- Raises: `ArrayShapeError` (If the data is not a 3x3 matrix.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.world_description.inertial_properties.NPMatrix3x3.__post_init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.world_description.inertial_properties.NPMatrix3x3.__post_init__`

#### `PrincipalAxes.T`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py:L139-L140`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py#L139-L140) (2 LOC)

```python
def T(self) -> Self
```

**Explanation:** Returns the transpose of the 3x3 principal-axes rotation matrix as `PrincipalAxes(data=self.data.T)`.

**Returns:** `Self`

**Implementation Details:**
- Key calls: `PrincipalAxes`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py:229 (InertiaTensor.from_principal_moments_and_axes)`

#### `PrincipalAxes.from_rotation_matrix`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py:L143-L148`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py#L143-L148) (6 LOC)

```python
@classmethod
def from_rotation_matrix(cls, rotation_matrix: RotationMatrix)
```

**Explanation:** Construct PrincipalAxes from a RotationMatrix.

**Parameters:**
- `rotation_matrix`: `RotationMatrix`

**Returns:** Returns `cls(data=data)`.

**Implementation Details:**
- Key calls: `cls`, `rotation_matrix.to_np`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py:377 (MJCFParser.parse_inertial)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:982 (USDStageParser._parse_inertial)`
- Test references: `test/semantic_digital_twin_test/test_inertial/test_inertial.py:82 (TestComponentsAndAssembly.test_principal_axes_properties)`

#### `PrincipalAxes.to_rotation_matrix`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py:L150-L154`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py#L150-L154) (5 LOC)

```python
def to_rotation_matrix(self) -> RotationMatrix
```

**Explanation:** Convert PrincipalAxes to a RotationMatrix.

**Returns:** `RotationMatrix` — Returns `RotationMatrix(self.data)`.

**Implementation Details:**
- Key calls: `RotationMatrix`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:542 (BodyConverter._convert)`
- Test references: `test/semantic_digital_twin_test/test_inertial/test_inertial.py:84 (TestComponentsAndAssembly.test_principal_axes_properties)`

### Class `InertiaTensor`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py:L158-L252`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py#L158-L252) | **Bases:** `NPMatrix3x3` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 14 prod, 7 test

Represents the inertia tensor of a body in a given coordinate frame.

The inertia tensor is a symmetric positive semi-definite 3x3 matrix.
https://en.wikipedia.org/wiki/Moment_of_inertia#Definition_2

#### `InertiaTensor.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py:L166-L179`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py#L166-L179) (14 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** `NPMatrix3x3.__post_init__`, which also rejects a matrix that is no
inertia tensor.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `np.allclose`, `AsymmetricInertiaTensorError`, `np.any`, `NegativeMomentOfInertiaError`, `np.diag`, `super().__post_init__`, `super`
- Raises: `ArrayShapeError` (If the data is not a 3x3 matrix.); `AsymmetricInertiaTensorError` (If the matrix is not symmetric.); `NegativeMomentOfInertiaError` (If a moment on the diagonal is negative.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.world_description.inertial_properties.NPMatrix3x3.__post_init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.world_description.inertial_properties.NPMatrix3x3.__post_init__`

#### `InertiaTensor.from_values`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py:L182-L203`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py#L182-L203) (22 LOC)

```python
@classmethod
def from_values(cls, ixx: float, iyy: float, izz: float, ixy: float, ixz: float, iyz: float) -> Self
```

**Explanation:** Construct inertia tensor from individual components.

**Parameters:**
- `ixx`: `float` — Moment of inertia about x-axis
- `iyy`: `float` — Moment of inertia about y-axis
- `izz`: `float` — Moment of inertia about z-axis
- `ixy`: `float` — Product of inertia xy
- `ixz`: `float` — Product of inertia xz
- `iyz`: `float` — Product of inertia yz

**Returns:** `Self` — InertiaTensor

**Implementation Details:**
- Key calls: `InertiaTensor`, `np.array`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 3)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:621 (GazeboParser.parse_inertial)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py:363 (MJCFParser.parse_inertial)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/urdf.py:409 (URDFParser.parse_inertial)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py:276 (Inertial)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py:292 (Inertial.negligible)`
- Test references: `test/semantic_digital_twin_test/test_inertial/test_inertial.py:104 (TestComponentsAndAssembly.test_inertia_tensor_properties)`, `test/semantic_digital_twin_test/test_inertial/test_inertial.py:164 (test_an_inertia_tensor_rejects_a_negative_moment_of_inertia)`, `test/semantic_digital_twin_test/test_orm/test_orm.py:474 (world_with_box)`

#### `InertiaTensor.to_values`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py:L205-L217`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py#L205-L217) (13 LOC)

```python
def to_values(self) -> tuple[float, float, float, float, float, float]
```

**Explanation:** Return the individual components of the inertia tensor.

**Returns:** `tuple[float, float, float, float, float, float]` — (ixx, iyy, izz, ixy, ixz, iyz)

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/semantic_digital_twin_test/test_adapters/test_urdf.py:294 (test_declared_link_inertial_is_imported)`, `test/semantic_digital_twin_test/test_inertial/test_inertial.py:112 (TestComponentsAndAssembly.test_inertia_tensor_properties)`

#### `InertiaTensor.from_principal_moments_and_axes`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py:L220-L230`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py#L220-L230) (11 LOC)

```python
@classmethod
def from_principal_moments_and_axes(cls, moments: PrincipalMoments, axes: PrincipalAxes=PrincipalAxes(data=np.eye(3))) -> Self
```

**Explanation:** Construct from principal representation:
R * I_diag * R^T

**Parameters:**
- `moments`: `PrincipalMoments`
- `axes`: `PrincipalAxes` = `PrincipalAxes(data=np.eye(3))`

**Returns:** `Self` — Returns `InertiaTensor(data=data.data)`.

**Implementation Details:**
- Key calls: `InertiaTensor`, `moments.as_matrix`, `axes.T`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py:384 (MJCFParser.parse_inertial)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/usd/parser.py:980 (USDStageParser._parse_inertial)`
- Test references: `test/semantic_digital_twin_test/test_inertial/test_inertial.py:101 (TestComponentsAndAssembly.test_inertia_tensor_properties)`

#### `InertiaTensor.to_principal_moments_and_axes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py:L232-L252`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py#L232-L252) (21 LOC)

```python
def to_principal_moments_and_axes(self, sorted_array: NDArray | None=None) -> tuple[PrincipalMoments, PrincipalAxes]
```

**Explanation:** Decompose inertia tensor into principal moments and axes.

The principal moments will be sorted if sorted_array is provided.

**Parameters:**
- `sorted_array`: `NDArray | None` = `None` — Optional array to sort the principal moments and axes (e.g., [2, 1, 0], [4.5, 6.4, 1.2]).

**Returns:** `tuple[PrincipalMoments, PrincipalAxes]` — (PrincipalMoments, PrincipalAxes)

**Implementation Details:**
- Key calls: `PrincipalAxes`, `PrincipalMoments.from_values`, `np.linalg.det`, `np.argsort`, `np.eye`, `np.linalg.eigh`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:540 (BodyConverter._convert)`
- Test references: `test/semantic_digital_twin_test/test_inertial/test_inertial.py:119 (TestComponentsAndAssembly.test_inertia_tensor_properties)`

### Class `Inertial`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py:L256-L293`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py#L256-L293) | **Decorators:** `@dataclass` | **Class references:** 20 prod, 28 test

Represents the inertial properties of a body.

https://mujoco.readthedocs.io/en/stable/XMLreference.html#body-inertial

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `mass` | `float` | `1.0` | The mass of the body in kilograms. |
| `center_of_mass` | `Point3` | `field(default_factory=Point3)` | The center of mass of the body.  If a force acts through the COM, the body experiences pure translation, no torque |
| `inertia` | `InertiaTensor` | `field(default_factory=lambda: InertiaTensor.from_values(1.0, 1.0, 1.0, 0.0, 0.0, 0.0))` | The inertia tensor of the body about its center of mass, expressed in the body's local coordinate frame. |

#### `Inertial.negligible`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py:L284-L293`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py#L284-L293) (10 LOC)

```python
@classmethod
def negligible(cls) -> Self
```

**Explanation:** Implementation defined in source.

**Returns:** `Self` — The inertial of a body whose material belongs to another body it is fixed to: too light for a simulator to notice, yet stated, so that no simulator weighs the body by its shapes instead.

**Implementation Details:**
- Key calls: `cls`, `InertiaTensor.from_values`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:223 (PartSplitter._cut)`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_candidates.py:611 (test_a_handle_split_off_a_shape_leaves_the_whole_its_inertia)`
