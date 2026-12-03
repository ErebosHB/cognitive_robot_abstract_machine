[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.io.cas_annotation_codecs`

- **Source:** [`robokudo/src/robokudo/io/cas_annotation_codecs.py`](../../../../../../robokudo/src/robokudo/io/cas_annotation_codecs.py) (129 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 2 classes, 4 top-level functions, 8 total functions/methods (8 active, 0 test-only, 0 unreferenced)

## Overview

Implements `krrood` `ExternalClassJSONSerializer` codecs for CAS annotation serialization (`Open3DPointCloudJSONSerializer` via base64 PCD payloads and `NumpyScalarJSONSerializer` with dtype metadata) together with `serialize_annotations`, `deserialize_annotations`, `krrood_to_json`, and `krrood_from_json` helpers.

> **Module docstring:** KRROOD-backed codecs for CAS annotation serialization.

## Contents

- **Top-Level Functions:** [`serialize_annotations`](#serialize_annotations), [`deserialize_annotations`](#deserialize_annotations), [`krrood_to_json`](#krrood_to_json), [`krrood_from_json`](#krrood_from_json)
- **Classes:** [`Open3DPointCloudJSONSerializer`](#class-open3dpointcloudjsonserializer) (2 methods), [`NumpyScalarJSONSerializer`](#class-numpyscalarjsonserializer) (2 methods)

## Top-Level Functions

### `serialize_annotations`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/cas_annotation_codecs.py:L97-L101`](../../../../../../robokudo/src/robokudo/io/cas_annotation_codecs.py#L97-L101) (5 LOC)

```python
def serialize_annotations(annotations: list[Any]) -> list[dict[str, Any]]
```

**Explanation:** Serialize annotation objects with the KRROOD serializer.

**Parameters:**
- `annotations`: `list[Any]`

**Returns:** `list[dict[str, Any]]` — Returns `[to_json(annotation) for annotation in annotations]`.

**Implementation Details:**
- Key calls: `to_json`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 6)
- Intra-package callers: `robokudo/src/robokudo/annotators/annotation_writer.py:75 (AnnotationStorageWriter.update)`, `robokudo/src/robokudo/annotators/annotation_writer.py:157 (AnnotationPublisherWriter.update)`, `robokudo/src/robokudo/io/storage.py:349 (Storage.generate_dict_from_real_cas)`
- Test references: `test/robokudo_test/test_cas_annotation_codecs.py:89 (test_cloud_annotation_serialization_roundtrip_preserves_point_cloud)`, `test/robokudo_test/test_cas_annotation_codecs.py:103 (test_shape_annotation_serialization_roundtrip_preserves_metadata)`, `test/robokudo_test/test_cas_annotation_codecs.py:122 (test_sphere_annotation_serialization_roundtrip_preserves_radius)`, `test/robokudo_test/test_cas_annotation_codecs.py:141 (test_cylinder_annotation_serialization_roundtrip_preserves_dimensions)`, `test/robokudo_test/test_cas_annotation_codecs.py:161 (test_body_keypoint_annotation_serialization_roundtrip_preserves_keypoints_and_kind)` (+1 more)

### `deserialize_annotations`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/cas_annotation_codecs.py:L104-L115`](../../../../../../robokudo/src/robokudo/io/cas_annotation_codecs.py#L104-L115) (12 LOC)

```python
def deserialize_annotations(data: Any, **kwargs: Any) -> list[Any]
```

**Explanation:** Deserialize annotation payloads with optional constructor keyword arguments.

**Parameters:**
- `data`: `Any`
- `**kwargs`: `Any`

**Returns:** `list[Any]`

**Implementation Details:**
- Key calls: `from_json`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 9)
- Intra-package callers: `robokudo/src/robokudo/io/storage.py:333 (Storage.load_annotations_from_mongo_in_cas)`
- Test references: `test/robokudo_test/test_cas_annotation_codecs.py:25 (test_deserialize_annotations_none_returns_empty_list)`, `test/robokudo_test/test_cas_annotation_codecs.py:38 (test_deserialize_annotations_forwards_kwargs_for_lists)`, `test/robokudo_test/test_cas_annotation_codecs.py:55 (test_deserialize_annotations_forwards_kwargs_for_single_item)`, `test/robokudo_test/test_cas_annotation_codecs.py:90 (test_cloud_annotation_serialization_roundtrip_preserves_point_cloud)`, `test/robokudo_test/test_cas_annotation_codecs.py:104 (test_shape_annotation_serialization_roundtrip_preserves_metadata)` (+4 more)

### `krrood_to_json`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/cas_annotation_codecs.py:L118-L122`](../../../../../../robokudo/src/robokudo/io/cas_annotation_codecs.py#L118-L122) (5 LOC)

```python
def krrood_to_json(value: Any) -> Any
```

**Explanation:** Serialize an arbitrary value with KRROOD.

**Parameters:**
- `value`: `Any`

**Returns:** `Any` — Returns `to_json(value)`.

**Implementation Details:**
- Key calls: `to_json`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/io/cas_view_codecs.py:591 (KrroodCodec.can_encode)`, `robokudo/src/robokudo/io/cas_view_codecs.py:602 (KrroodCodec.encode)`

### `krrood_from_json`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/cas_annotation_codecs.py:L125-L129`](../../../../../../robokudo/src/robokudo/io/cas_annotation_codecs.py#L125-L129) (5 LOC)

```python
def krrood_from_json(value: Any, **kwargs: Any) -> Any
```

**Explanation:** Deserialize an arbitrary value with KRROOD.

**Parameters:**
- `value`: `Any`
- `**kwargs`: `Any`

**Returns:** `Any` — Returns `from_json(value, **kwargs)`.

**Implementation Details:**
- Key calls: `from_json`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/io/cas_view_codecs.py:611 (KrroodCodec.decode)`

## Classes

### Class `Open3DPointCloudJSONSerializer`

**Source:** [`robokudo/src/robokudo/io/cas_annotation_codecs.py:L33-L63`](../../../../../../robokudo/src/robokudo/io/cas_annotation_codecs.py#L33-L63) | **Bases:** `ExternalClassJSONSerializer[o3d.geometry.PointCloud]` | **Class references:** 0 prod, 0 test

Serialize Open3D point clouds using base64-encoded PCD payloads.

#### `Open3DPointCloudJSONSerializer.to_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/cas_annotation_codecs.py:L41-L50`](../../../../../../robokudo/src/robokudo/io/cas_annotation_codecs.py#L41-L50) (10 LOC)

```python
@classmethod
def to_json(cls, *, instance: o3d.geometry.PointCloud, **kwargs: Any) -> dict[str, Any]
```

**Explanation:** Convert an Open3D point cloud into a JSON-compatible payload.

**Parameters:**
- `instance`: `o3d.geometry.PointCloud` — The object to convert.
- `**kwargs`: `Any` — Keyword arguments to hand on to the `to_json` calls for the values the object holds.

**Returns:** `dict[str, Any]` — The JSON serializable dictionary.

**Implementation Details:**
- Key calls: `get_full_class_name`, `type`, `encode_open3d_point_cloud_to_base64_pcd`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.ExternalClassJSONSerializer.to_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.ExternalClassJSONSerializer.to_json`

#### `Open3DPointCloudJSONSerializer.from_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/cas_annotation_codecs.py:L53-L63`](../../../../../../robokudo/src/robokudo/io/cas_annotation_codecs.py#L53-L63) (11 LOC)

```python
@classmethod
def from_json(cls, *, data: dict[str, Any], clazz: type[o3d.geometry.PointCloud], **kwargs: Any) -> o3d.geometry.PointCloud
```

**Explanation:** Restore an Open3D point cloud from a JSON payload.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON serializable dictionary.
- `clazz`: `type[o3d.geometry.PointCloud]` — The class type to instantiate.
- `**kwargs`: `Any` — Additional keyword arguments for instantiation.

**Returns:** `o3d.geometry.PointCloud` — The instantiated class object.

**Implementation Details:**
- Key calls: `decode_open3d_point_cloud_from_base64_pcd`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.ExternalClassJSONSerializer.from_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.ExternalClassJSONSerializer.from_json`

### Class `NumpyScalarJSONSerializer`

**Source:** [`robokudo/src/robokudo/io/cas_annotation_codecs.py:L66-L94`](../../../../../../robokudo/src/robokudo/io/cas_annotation_codecs.py#L66-L94) | **Bases:** `ExternalClassJSONSerializer[np.generic]` | **Class references:** 0 prod, 2 test

Serialize NumPy scalar values with dtype-preserving metadata.

#### `NumpyScalarJSONSerializer.to_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/cas_annotation_codecs.py:L72-L80`](../../../../../../robokudo/src/robokudo/io/cas_annotation_codecs.py#L72-L80) (9 LOC)

```python
@classmethod
def to_json(cls, *, instance: np.generic, **kwargs: Any) -> dict[str, Any]
```

**Explanation:** Convert a NumPy scalar value to JSON-compatible data.

**Parameters:**
- `instance`: `np.generic` — The object to convert.
- `**kwargs`: `Any` — Keyword arguments to hand on to the `to_json` calls for the values the object holds.

**Returns:** `dict[str, Any]` — The JSON serializable dictionary.

**Implementation Details:**
- Key calls: `get_full_class_name`, `type`, `str`, `instance.item`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.ExternalClassJSONSerializer.to_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.ExternalClassJSONSerializer.to_json`

#### `NumpyScalarJSONSerializer.from_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/cas_annotation_codecs.py:L83-L94`](../../../../../../robokudo/src/robokudo/io/cas_annotation_codecs.py#L83-L94) (12 LOC)

```python
@classmethod
def from_json(cls, *, data: dict[str, Any], clazz: type[np.generic], **kwargs: Any) -> Any
```

**Explanation:** Recreate a NumPy scalar value from serialized data.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON serializable dictionary.
- `clazz`: `type[np.generic]` — The class type to instantiate.
- `**kwargs`: `Any` — Additional keyword arguments for instantiation.

**Returns:** `Any` — The instantiated class object.

**Implementation Details:**
- Key calls: `np.array(data['value'], dtype=dtype).item`, `np.array`, `np.dtype`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.ExternalClassJSONSerializer.from_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.ExternalClassJSONSerializer.from_json`
