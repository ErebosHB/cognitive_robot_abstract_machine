[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.io.open3d_codec_utils`

- **Source:** [`robokudo/src/robokudo/io/open3d_codec_utils.py`](../../../../../../robokudo/src/robokudo/io/open3d_codec_utils.py) (42 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 0 classes, 3 top-level functions, 3 total functions/methods (3 active, 0 test-only, 0 unreferenced)

## Overview

Provides shared Open3D point-cloud serialization primitives (`is_open3d_point_cloud`, `encode_open3d_point_cloud_to_base64_pcd`, `decode_open3d_point_cloud_from_base64_pcd`) reused by both CAS view codecs and annotation codecs.

> **Module docstring:** Shared Open3D serialization helpers for CAS codecs.

## Contents

- **Top-Level Functions:** [`is_open3d_point_cloud`](#is_open3d_point_cloud), [`encode_open3d_point_cloud_to_base64_pcd`](#encode_open3d_point_cloud_to_base64_pcd), [`decode_open3d_point_cloud_from_base64_pcd`](#decode_open3d_point_cloud_from_base64_pcd)

## Top-Level Functions

### `is_open3d_point_cloud`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/open3d_codec_utils.py:L14-L18`](../../../../../../robokudo/src/robokudo/io/open3d_codec_utils.py#L14-L18) (5 LOC)

```python
def is_open3d_point_cloud(value: Any) -> bool
```

**Explanation:** Return `True` when `value` is an Open3D point cloud.

**Parameters:**
- `value`: `Any`

**Returns:** `bool` — Returns `isinstance(value, o3d.geometry.PointCloud)`.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `robokudo/src/robokudo/io/cas_view_codecs.py:360 (Open3DPointCloudCodec.can_encode)`
- Test references: `test/robokudo_test/test_open3d_codec_utils.py:38 (test_is_open3d_point_cloud_detects_type)`, `test/robokudo_test/test_open3d_codec_utils.py:39 (test_is_open3d_point_cloud_detects_type)`

### `encode_open3d_point_cloud_to_base64_pcd`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/open3d_codec_utils.py:L21-L30`](../../../../../../robokudo/src/robokudo/io/open3d_codec_utils.py#L21-L30) (10 LOC)

```python
def encode_open3d_point_cloud_to_base64_pcd(point_cloud: Any) -> str
```

**Explanation:** Encode an Open3D point cloud to a base64-encoded PCD payload.

**Parameters:**
- `point_cloud`: `Any`

**Returns:** `str` — Returns `payload`.

**Implementation Details:**
- Key calls: `temp_file.close`, `base64.b64encode(temp_file.read()).decode`, `base64.b64encode`, `temp_file.read`, `temp_file.seek`, `o3d.io.write_point_cloud`, `tempfile.NamedTemporaryFile`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/io/cas_annotation_codecs.py:49 (Open3DPointCloudJSONSerializer.to_json)`, `robokudo/src/robokudo/io/cas_view_codecs.py:368 (Open3DPointCloudCodec.encode)`
- Test references: `test/robokudo_test/test_open3d_codec_utils.py:22 (test_open3d_point_cloud_base64_pcd_roundtrip)`

### `decode_open3d_point_cloud_from_base64_pcd`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/open3d_codec_utils.py:L33-L42`](../../../../../../robokudo/src/robokudo/io/open3d_codec_utils.py#L33-L42) (10 LOC)

```python
def decode_open3d_point_cloud_from_base64_pcd(payload: str) -> Any
```

**Explanation:** Decode a base64-encoded PCD payload into an Open3D point cloud.

**Parameters:**
- `payload`: `str`

**Returns:** `Any` — Returns `point_cloud`.

**Implementation Details:**
- Key calls: `temp_file.close`, `o3d.io.read_point_cloud`, `temp_file.flush`, `temp_file.write`, `base64.b64decode`, `payload.encode`, `tempfile.NamedTemporaryFile`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `robokudo/src/robokudo/io/cas_annotation_codecs.py:63 (Open3DPointCloudJSONSerializer.from_json)`, `robokudo/src/robokudo/io/cas_view_codecs.py:376 (Open3DPointCloudCodec.decode)`
- Test references: `test/robokudo_test/test_open3d_codec_utils.py:23 (test_open3d_point_cloud_base64_pcd_roundtrip)`, `test/robokudo_test/test_open3d_codec_utils.py:32 (test_decode_open3d_point_cloud_invalid_base64_results_in_empty_cloud)`
