[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.io.cas_view_codecs`

- **Source:** [`robokudo/src/robokudo/io/cas_view_codecs.py`](../../../../../../robokudo/src/robokudo/io/cas_view_codecs.py) (724 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 14 classes, 7 top-level functions, 51 total functions/methods (49 active, 0 test-only, 2 unreferenced)

## Overview

Implements the `CASViewCodecRegistry` and view-specific codecs (including `CameraObservationCodec`) responsible for encoding and decoding `CAS` views, images, point clouds, and `CameraObservation` payloads to/from MongoDB storage while resolving `semantic_digital_twin` entity UUIDs.

> **Module docstring:** Codec registry and serializers for CAS view persistence.

## Contents

- **Top-Level Functions:** [`_recursive_convert`](#_recursive_convert), [`_ros_message_to_dict`](#_ros_message_to_dict), [`_dict_to_ros_message`](#_dict_to_ros_message), [`_is_json_primitive`](#_is_json_primitive), [`_is_json_like`](#_is_json_like), [`_full_type_name`](#_full_type_name), [`_load_type`](#_load_type)
- **Classes:** [`ViewPayload`](#class-viewpayload) (2 methods), [`ViewCodec`](#class-viewcodec) (3 methods), [`JsonLikeCodec`](#class-jsonlikecodec) (3 methods), [`TupleCodec`](#class-tuplecodec) (3 methods), [`BytesCodec`](#class-bytescodec) (3 methods), [`NumpyCodec`](#class-numpycodec) (3 methods), [`RosMessageCodec`](#class-rosmessagecodec) (3 methods), [`Open3DPointCloudCodec`](#class-open3dpointcloudcodec) (3 methods), [`StampedTransformCodec`](#class-stampedtransformcodec) (3 methods), [`HomogeneousTransformationMatrixCodec`](#class-homogeneoustransformationmatrixcodec) (3 methods), [`RecordedCameraObservation`](#class-recordedcameraobservation) (0 methods), [`CameraObservationCodec`](#class-cameraobservationcodec) (5 methods), [`KrroodCodec`](#class-krroodcodec) (3 methods), [`CASViewCodecRegistry`](#class-casviewcodecregistry) (7 methods)

## Top-Level Functions

### `_recursive_convert`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/cas_view_codecs.py:L39-L51`](../../../../../../robokudo/src/robokudo/io/cas_view_codecs.py#L39-L51) (13 LOC)

```python
def _recursive_convert(value: Any) -> Any
```

**Explanation:** Recursively convert non-JSON-friendly array-like values into plain containers.

**Parameters:**
- `value`: `Any`

**Returns:** `Any`

**Implementation Details:**
- Recursive implementation.
- Key calls: `isinstance`, `_recursive_convert`, `value.items`, `value.tolist`, `list`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/io/cas_view_codecs.py:66 (_ros_message_to_dict)`, `robokudo/src/robokudo/io/cas_view_codecs.py:64 (_ros_message_to_dict)`

### `_ros_message_to_dict`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/cas_view_codecs.py:L54-L67`](../../../../../../robokudo/src/robokudo/io/cas_view_codecs.py#L54-L67) (14 LOC)

```python
def _ros_message_to_dict(msg: Any) -> dict[str, Any]
```

**Explanation:** Convert a ROS message object into plain dictionary data.

**Parameters:**
- `msg`: `Any`

**Returns:** `dict[str, Any]` — Returns `result`.

**Implementation Details:**
- Recursive implementation.
- Key calls: `msg.get_fields_and_field_types().items`, `msg.get_fields_and_field_types`, `getattr`, `hasattr`, `_ros_message_to_dict`, `isinstance`, `_recursive_convert`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/io/cas_view_codecs.py:337 (RosMessageCodec.encode)`

### `_dict_to_ros_message`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/cas_view_codecs.py:L70-L86`](../../../../../../robokudo/src/robokudo/io/cas_view_codecs.py#L70-L86) (17 LOC)

```python
def _dict_to_ros_message(message_type: type[Any], data_dict: dict[str, Any]) -> Any
```

**Explanation:** Populate a ROS message instance from plain dictionary data.

**Parameters:**
- `message_type`: `type[Any]`
- `data_dict`: `dict[str, Any]`

**Returns:** `Any` — Returns `msg`.

**Implementation Details:**
- Recursive implementation.
- Key calls: `msg.get_fields_and_field_types().items`, `msg.get_fields_and_field_types`, `getattr`, `hasattr`, `setattr`, `_dict_to_ros_message`, `type`, `isinstance`, `message_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/io/cas_view_codecs.py:346 (RosMessageCodec.decode)`

### `_is_json_primitive`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/cas_view_codecs.py:L89-L93`](../../../../../../robokudo/src/robokudo/io/cas_view_codecs.py#L89-L93) (5 LOC)

```python
def _is_json_primitive(value: Any) -> bool
```

**Explanation:** Return `True` when a value is a JSON primitive.

**Parameters:**
- `value`: `Any`

**Returns:** `bool` — Returns `value is None or isinstance(value, (bool, int, float, str))`.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/io/cas_view_codecs.py:100 (_is_json_like)`

### `_is_json_like`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/cas_view_codecs.py:L96-L106`](../../../../../../robokudo/src/robokudo/io/cas_view_codecs.py#L96-L106) (11 LOC)

```python
def _is_json_like(value: Any) -> bool
```

**Explanation:** Return `True` when a value can be represented as plain JSON data.

**Parameters:**
- `value`: `Any`

**Returns:** `bool`

**Implementation Details:**
- Recursive implementation.
- Key calls: `isinstance`, `all`, `_is_json_like`, `value.items`, `_is_json_primitive`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/io/cas_view_codecs.py:203 (JsonLikeCodec.can_encode)`

### `_full_type_name`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/cas_view_codecs.py:L109-L114`](../../../../../../robokudo/src/robokudo/io/cas_view_codecs.py#L109-L114) (6 LOC)

```python
def _full_type_name(value: Any) -> str
```

**Explanation:** Return the fully qualified type name for a value.

**Parameters:**
- `value`: `Any`

**Returns:** `str` — Returns `f'{clazz.__module__}.{clazz.__name__}'`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (10 sites) (cross-pkg: 0, intra-pkg: 10, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/io/cas_view_codecs.py:212 (JsonLikeCodec.encode)`, `robokudo/src/robokudo/io/cas_view_codecs.py:242 (TupleCodec.encode)`, `robokudo/src/robokudo/io/cas_view_codecs.py:273 (BytesCodec.encode)`, `robokudo/src/robokudo/io/cas_view_codecs.py:305 (NumpyCodec.encode)`, `robokudo/src/robokudo/io/cas_view_codecs.py:338 (RosMessageCodec.encode)`, `robokudo/src/robokudo/io/cas_view_codecs.py:369 (Open3DPointCloudCodec.encode)` (+4 more)

### `_load_type`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/cas_view_codecs.py:L117-L123`](../../../../../../robokudo/src/robokudo/io/cas_view_codecs.py#L117-L123) (7 LOC)

```python
def _load_type(type_name: str) -> type[Any]
```

**Explanation:** Load a Python type from its fully qualified name.

**Parameters:**
- `type_name`: `str`

**Returns:** `type[Any]` — Returns `getattr(module, class_name)`.

**Implementation Details:**
- Key calls: `getattr`, `importlib.import_module`, `type_name.rsplit`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/io/cas_view_codecs.py:345 (RosMessageCodec.decode)`

## Classes

### Class `ViewPayload`

**Source:** [`robokudo/src/robokudo/io/cas_view_codecs.py:L127-L159`](../../../../../../robokudo/src/robokudo/io/cas_view_codecs.py#L127-L159) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 37 prod, 2 test

Persistence envelope for a single CAS view.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `serializer_id` | `str` | *(required)* |  |
| `payload` | `Any` | *(required)* |  |
| `type_name` | `str` | *(required)* |  |
| `metadata` | `dict[str, Any]` | `field(default_factory=dict)` |  |

#### `ViewPayload.to_document`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/cas_view_codecs.py:L137-L147`](../../../../../../robokudo/src/robokudo/io/cas_view_codecs.py#L137-L147) (11 LOC)

```python
def to_document(self, *, view_name: str) -> dict[str, Any]
```

**Explanation:** Build a storage document for one encoded view.

**Parameters:**
- `view_name`: `str`

**Returns:** `dict[str, Any]` — Returns `{'view_name': view_name, 'serializer_id': self.serializer_id, 'type_name': self.type_name, 'payload': self.payload, 'metadata': self.metadata}`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/io/cas_view_codecs.py:680 (CASViewCodecRegistry.encode_view)`

#### `ViewPayload.from_document`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/cas_view_codecs.py:L150-L159`](../../../../../../robokudo/src/robokudo/io/cas_view_codecs.py#L150-L159) (10 LOC)

```python
@staticmethod
def from_document(*, document: dict[str, Any]) -> ViewPayload
```

**Explanation:** Create a payload object from a storage document.

**Parameters:**
- `document`: `dict[str, Any]`

**Returns:** `ViewPayload` — Returns `ViewPayload(serializer_id=document['serializer_id'], payload=document['payload'], type_name=document['type_name'], metadata=document.get('metadata', {}))`.

**Implementation Details:**
- Key calls: `ViewPayload`, `document.get`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/io/cas_view_codecs.py:693 (CASViewCodecRegistry.decode_view)`, `robokudo/src/robokudo/io/storage_reader_interface.py:175 (StorageReaderInterface._load_camera_payload)`
- Test references: `test/robokudo_test/test_camera_replay.py:197 (test_full_snapshot_replays_only_camera_context)`

### Class `ViewCodec`

**Source:** [`robokudo/src/robokudo/io/cas_view_codecs.py:L162-L189`](../../../../../../robokudo/src/robokudo/io/cas_view_codecs.py#L162-L189) | **Class references:** 13 prod, 0 test

Interface for encoding and decoding CAS view values.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `serializer_id` | `str` | *(required)* |  |

#### `ViewCodec.can_encode`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/cas_view_codecs.py:L169-L173`](../../../../../../robokudo/src/robokudo/io/cas_view_codecs.py#L169-L173) (5 LOC)

```python
def can_encode(self, *, value: Any) -> bool
```

**Explanation:** Return `True` when this codec can encode `value`.

**Parameters:**
- `value`: `Any`

**Returns:** `bool`

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `robokudo.io.cas_view_codecs.JsonLikeCodec.can_encode`, `robokudo.io.cas_view_codecs.TupleCodec.can_encode`, `robokudo.io.cas_view_codecs.BytesCodec.can_encode`, `robokudo.io.cas_view_codecs.NumpyCodec.can_encode`, `robokudo.io.cas_view_codecs.RosMessageCodec.can_encode`, `robokudo.io.cas_view_codecs.Open3DPointCloudCodec.can_encode`, `robokudo.io.cas_view_codecs.StampedTransformCodec.can_encode`, `robokudo.io.cas_view_codecs.HomogeneousTransformationMatrixCodec.can_encode` (+2 more)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/io/cas_view_codecs.py:648 (CASViewCodecRegistry._find_encoder)`

#### `ViewCodec.encode`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/cas_view_codecs.py:L175-L179`](../../../../../../robokudo/src/robokudo/io/cas_view_codecs.py#L175-L179) (5 LOC)

```python
def encode(self, *, value: Any) -> ViewPayload
```

**Explanation:** Encode a runtime value into a `ViewPayload`.

**Parameters:**
- `value`: `Any`

**Returns:** `ViewPayload`

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `robokudo.io.cas_view_codecs.JsonLikeCodec.encode`, `robokudo.io.cas_view_codecs.TupleCodec.encode`, `robokudo.io.cas_view_codecs.BytesCodec.encode`, `robokudo.io.cas_view_codecs.NumpyCodec.encode`, `robokudo.io.cas_view_codecs.RosMessageCodec.encode`, `robokudo.io.cas_view_codecs.Open3DPointCloudCodec.encode`, `robokudo.io.cas_view_codecs.StampedTransformCodec.encode`, `robokudo.io.cas_view_codecs.HomogeneousTransformationMatrixCodec.encode` (+2 more)
- Intra-package callers: `robokudo/src/robokudo/io/cas_view_codecs.py:680 (CASViewCodecRegistry.encode_view)`

#### `ViewCodec.decode`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/cas_view_codecs.py:L181-L189`](../../../../../../robokudo/src/robokudo/io/cas_view_codecs.py#L181-L189) (9 LOC)

```python
def decode(self, *, payload: ViewPayload, **kwargs: Any) -> Any
```

**Explanation:** Decode a persisted payload back into a runtime value.

**Parameters:**
- `payload`: `ViewPayload` — The persisted payload.
- `**kwargs`: `Any` — The keyword arguments that resolve world entities the payload refers to.

**Returns:** `Any`

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `robokudo.io.cas_view_codecs.JsonLikeCodec.decode`, `robokudo.io.cas_view_codecs.TupleCodec.decode`, `robokudo.io.cas_view_codecs.BytesCodec.decode`, `robokudo.io.cas_view_codecs.NumpyCodec.decode`, `robokudo.io.cas_view_codecs.RosMessageCodec.decode`, `robokudo.io.cas_view_codecs.Open3DPointCloudCodec.decode`, `robokudo.io.cas_view_codecs.StampedTransformCodec.decode`, `robokudo.io.cas_view_codecs.HomogeneousTransformationMatrixCodec.decode` (+2 more)
- Intra-package callers: `robokudo/src/robokudo/io/cas_view_codecs.py:695 (CASViewCodecRegistry.decode_view)`

### Class `JsonLikeCodec`

**Source:** [`robokudo/src/robokudo/io/cas_view_codecs.py:L192-L219`](../../../../../../robokudo/src/robokudo/io/cas_view_codecs.py#L192-L219) | **Bases:** `ViewCodec` | **Class references:** 1 prod, 0 test

Codec for plain JSON-like Python values.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `serializer_id` | `str` | `'json_like_v1'` |  |

#### `JsonLikeCodec.can_encode`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/cas_view_codecs.py:L199-L203`](../../../../../../robokudo/src/robokudo/io/cas_view_codecs.py#L199-L203) (5 LOC)

```python
def can_encode(self, *, value: Any) -> bool
```

**Explanation:** Check whether the value is already JSON-compatible.

**Parameters:**
- `value`: `Any`

**Returns:** `bool` — Returns `_is_json_like(value)`.

**Implementation Details:**
- Key calls: `_is_json_like`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `robokudo.io.cas_view_codecs.ViewCodec.can_encode`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/io/cas_view_codecs.py:648 (CASViewCodecRegistry._find_encoder)`

#### `JsonLikeCodec.encode`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/cas_view_codecs.py:L205-L213`](../../../../../../robokudo/src/robokudo/io/cas_view_codecs.py#L205-L213) (9 LOC)

```python
def encode(self, *, value: Any) -> ViewPayload
```

**Explanation:** Wrap a JSON-like value without further transformation.

**Parameters:**
- `value`: `Any`

**Returns:** `ViewPayload` — Returns `ViewPayload(serializer_id=self.serializer_id, payload=value, type_name=_full_type_name(value))`.

**Implementation Details:**
- Key calls: `ViewPayload`, `_full_type_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.io.cas_view_codecs.ViewCodec.encode) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.io.cas_view_codecs.ViewCodec.encode`

#### `JsonLikeCodec.decode`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/cas_view_codecs.py:L215-L219`](../../../../../../robokudo/src/robokudo/io/cas_view_codecs.py#L215-L219) (5 LOC)

```python
def decode(self, *, payload: ViewPayload, **kwargs: Any) -> Any
```

**Explanation:** Return the raw payload value.

**Parameters:**
- `payload`: `ViewPayload` — The persisted payload.
- `**kwargs`: `Any` — The keyword arguments that resolve world entities the payload refers to.

**Returns:** `Any` — Returns `payload.payload`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.io.cas_view_codecs.ViewCodec.decode) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.io.cas_view_codecs.ViewCodec.decode`

### Class `TupleCodec`

**Source:** [`robokudo/src/robokudo/io/cas_view_codecs.py:L222-L249`](../../../../../../robokudo/src/robokudo/io/cas_view_codecs.py#L222-L249) | **Bases:** `ViewCodec` | **Class references:** 1 prod, 0 test

Codec for tuple values.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `serializer_id` | `str` | `'tuple_v1'` |  |

#### `TupleCodec.can_encode`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/cas_view_codecs.py:L229-L233`](../../../../../../robokudo/src/robokudo/io/cas_view_codecs.py#L229-L233) (5 LOC)

```python
def can_encode(self, *, value: Any) -> bool
```

**Explanation:** Check whether the value is a tuple.

**Parameters:**
- `value`: `Any`

**Returns:** `bool` — Returns `isinstance(value, tuple)`.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `robokudo.io.cas_view_codecs.ViewCodec.can_encode`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/io/cas_view_codecs.py:648 (CASViewCodecRegistry._find_encoder)`

#### `TupleCodec.encode`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/cas_view_codecs.py:L235-L243`](../../../../../../robokudo/src/robokudo/io/cas_view_codecs.py#L235-L243) (9 LOC)

```python
def encode(self, *, value: tuple[Any, ...]) -> ViewPayload
```

**Explanation:** Encode a tuple as a list payload.

**Parameters:**
- `value`: `tuple[Any, ...]`

**Returns:** `ViewPayload` — Returns `ViewPayload(serializer_id=self.serializer_id, payload=list(value), type_name=_full_type_name(value))`.

**Implementation Details:**
- Key calls: `ViewPayload`, `list`, `_full_type_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.io.cas_view_codecs.ViewCodec.encode) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.io.cas_view_codecs.ViewCodec.encode`

#### `TupleCodec.decode`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/cas_view_codecs.py:L245-L249`](../../../../../../robokudo/src/robokudo/io/cas_view_codecs.py#L245-L249) (5 LOC)

```python
def decode(self, *, payload: ViewPayload, **kwargs: Any) -> tuple[Any, ...]
```

**Explanation:** Decode list payload data back to a tuple.

**Parameters:**
- `payload`: `ViewPayload` — The persisted payload.
- `**kwargs`: `Any` — The keyword arguments that resolve world entities the payload refers to.

**Returns:** `tuple[Any, ...]` — Returns `tuple(payload.payload)`.

**Implementation Details:**
- Key calls: `tuple`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.io.cas_view_codecs.ViewCodec.decode) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.io.cas_view_codecs.ViewCodec.decode`

### Class `BytesCodec`

**Source:** [`robokudo/src/robokudo/io/cas_view_codecs.py:L252-L280`](../../../../../../robokudo/src/robokudo/io/cas_view_codecs.py#L252-L280) | **Bases:** `ViewCodec` | **Class references:** 1 prod, 0 test

Codec for raw bytes data.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `serializer_id` | `str` | `'bytes_v1'` |  |

#### `BytesCodec.can_encode`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/cas_view_codecs.py:L259-L263`](../../../../../../robokudo/src/robokudo/io/cas_view_codecs.py#L259-L263) (5 LOC)

```python
def can_encode(self, *, value: Any) -> bool
```

**Explanation:** Check whether the value is `bytes` or `bytearray`.

**Parameters:**
- `value`: `Any`

**Returns:** `bool` — Returns `isinstance(value, (bytes, bytearray))`.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `robokudo.io.cas_view_codecs.ViewCodec.can_encode`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/io/cas_view_codecs.py:648 (CASViewCodecRegistry._find_encoder)`

#### `BytesCodec.encode`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/cas_view_codecs.py:L265-L274`](../../../../../../robokudo/src/robokudo/io/cas_view_codecs.py#L265-L274) (10 LOC)

```python
def encode(self, *, value: bytes | bytearray) -> ViewPayload
```

**Explanation:** Encode bytes as a base64 text payload.

**Parameters:**
- `value`: `bytes | bytearray`

**Returns:** `ViewPayload` — Returns `ViewPayload(serializer_id=self.serializer_id, payload=base64.b64encode(as_bytes).decode('ascii'), type_name=_full_type_name(value))`.

**Implementation Details:**
- Key calls: `ViewPayload`, `base64.b64encode(as_bytes).decode`, `base64.b64encode`, `_full_type_name`, `bytes`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.io.cas_view_codecs.ViewCodec.encode) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.io.cas_view_codecs.ViewCodec.encode`

#### `BytesCodec.decode`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/cas_view_codecs.py:L276-L280`](../../../../../../robokudo/src/robokudo/io/cas_view_codecs.py#L276-L280) (5 LOC)

```python
def decode(self, *, payload: ViewPayload, **kwargs: Any) -> bytes
```

**Explanation:** Decode base64 text payload into raw bytes.

**Parameters:**
- `payload`: `ViewPayload` — The persisted payload.
- `**kwargs`: `Any` — The keyword arguments that resolve world entities the payload refers to.

**Returns:** `bytes` — Returns `base64.b64decode(payload.payload.encode('ascii'))`.

**Implementation Details:**
- Key calls: `base64.b64decode`, `payload.payload.encode`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.io.cas_view_codecs.ViewCodec.decode) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.io.cas_view_codecs.ViewCodec.decode`

### Class `NumpyCodec`

**Source:** [`robokudo/src/robokudo/io/cas_view_codecs.py:L283-L315`](../../../../../../robokudo/src/robokudo/io/cas_view_codecs.py#L283-L315) | **Bases:** `ViewCodec` | **Class references:** 1 prod, 0 test

Codec for NumPy arrays.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `serializer_id` | `str` | `'numpy_npy_base64_v1'` |  |

#### `NumpyCodec.can_encode`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/cas_view_codecs.py:L290-L294`](../../../../../../robokudo/src/robokudo/io/cas_view_codecs.py#L290-L294) (5 LOC)

```python
def can_encode(self, *, value: Any) -> bool
```

**Explanation:** Check whether the value is a NumPy array.

**Parameters:**
- `value`: `Any`

**Returns:** `bool` — Returns `isinstance(value, np.ndarray)`.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `robokudo.io.cas_view_codecs.ViewCodec.can_encode`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/io/cas_view_codecs.py:648 (CASViewCodecRegistry._find_encoder)`

#### `NumpyCodec.encode`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/cas_view_codecs.py:L296-L307`](../../../../../../robokudo/src/robokudo/io/cas_view_codecs.py#L296-L307) (12 LOC)

```python
def encode(self, *, value: np.ndarray) -> ViewPayload
```

**Explanation:** Encode a NumPy array as base64 encoded `.npy` data.

**Parameters:**
- `value`: `np.ndarray`

**Returns:** `ViewPayload` — Returns `ViewPayload(serializer_id=self.serializer_id, payload=base64.b64encode(mem_file.getvalue()).decode('ascii'), type_name=_full_type_name(value), metadata={'dtype': str(value.dtype), `.

**Implementation Details:**
- Key calls: `ViewPayload`, `base64.b64encode(mem_file.getvalue()).decode`, `base64.b64encode`, `mem_file.getvalue`, `_full_type_name`, `str`, `list`, `np.save`, `io.BytesIO`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.io.cas_view_codecs.ViewCodec.encode) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.io.cas_view_codecs.ViewCodec.encode`

#### `NumpyCodec.decode`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/cas_view_codecs.py:L309-L315`](../../../../../../robokudo/src/robokudo/io/cas_view_codecs.py#L309-L315) (7 LOC)

```python
def decode(self, *, payload: ViewPayload, **kwargs: Any) -> np.ndarray
```

**Explanation:** Decode base64 encoded `.npy` payload data.

**Parameters:**
- `payload`: `ViewPayload` — The persisted payload.
- `**kwargs`: `Any` — The keyword arguments that resolve world entities the payload refers to.

**Returns:** `np.ndarray` — Returns `np.load(mem_file)`.

**Implementation Details:**
- Key calls: `np.load`, `mem_file.seek`, `io.BytesIO`, `base64.b64decode`, `payload.payload.encode`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.io.cas_view_codecs.ViewCodec.decode) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.io.cas_view_codecs.ViewCodec.decode`

### Class `RosMessageCodec`

**Source:** [`robokudo/src/robokudo/io/cas_view_codecs.py:L318-L346`](../../../../../../robokudo/src/robokudo/io/cas_view_codecs.py#L318-L346) | **Bases:** `ViewCodec` | **Class references:** 1 prod, 0 test

Codec for ROS message instances.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `serializer_id` | `str` | `'ros_message_v1'` |  |

#### `RosMessageCodec.can_encode`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/cas_view_codecs.py:L325-L329`](../../../../../../robokudo/src/robokudo/io/cas_view_codecs.py#L325-L329) (5 LOC)

```python
def can_encode(self, *, value: Any) -> bool
```

**Explanation:** Check whether the value looks like a ROS message.

**Parameters:**
- `value`: `Any`

**Returns:** `bool` — Returns `hasattr(value, 'get_fields_and_field_types')`.

**Implementation Details:**
- Key calls: `hasattr`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `robokudo.io.cas_view_codecs.ViewCodec.can_encode`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/io/cas_view_codecs.py:648 (CASViewCodecRegistry._find_encoder)`

#### `RosMessageCodec.encode`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/cas_view_codecs.py:L331-L339`](../../../../../../robokudo/src/robokudo/io/cas_view_codecs.py#L331-L339) (9 LOC)

```python
def encode(self, *, value: Any) -> ViewPayload
```

**Explanation:** Encode a ROS message to dictionary payload data.

**Parameters:**
- `value`: `Any`

**Returns:** `ViewPayload` — Returns `ViewPayload(serializer_id=self.serializer_id, payload=_ros_message_to_dict(value), type_name=_full_type_name(value))`.

**Implementation Details:**
- Key calls: `ViewPayload`, `_ros_message_to_dict`, `_full_type_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.io.cas_view_codecs.ViewCodec.encode) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.io.cas_view_codecs.ViewCodec.encode`

#### `RosMessageCodec.decode`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/cas_view_codecs.py:L341-L346`](../../../../../../robokudo/src/robokudo/io/cas_view_codecs.py#L341-L346) (6 LOC)

```python
def decode(self, *, payload: ViewPayload, **kwargs: Any) -> Any
```

**Explanation:** Decode dictionary payload data to a ROS message object.

**Parameters:**
- `payload`: `ViewPayload` — The persisted payload.
- `**kwargs`: `Any` — The keyword arguments that resolve world entities the payload refers to.

**Returns:** `Any` — Returns `_dict_to_ros_message(message_type, payload.payload)`.

**Implementation Details:**
- Key calls: `_dict_to_ros_message`, `_load_type`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.io.cas_view_codecs.ViewCodec.decode) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.io.cas_view_codecs.ViewCodec.decode`

### Class `Open3DPointCloudCodec`

**Source:** [`robokudo/src/robokudo/io/cas_view_codecs.py:L349-L376`](../../../../../../robokudo/src/robokudo/io/cas_view_codecs.py#L349-L376) | **Bases:** `ViewCodec` | **Class references:** 1 prod, 0 test

Codec for Open3D point cloud values.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `serializer_id` | `str` | `'open3d_pointcloud_pcd_base64_v1'` |  |

#### `Open3DPointCloudCodec.can_encode`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/cas_view_codecs.py:L356-L360`](../../../../../../robokudo/src/robokudo/io/cas_view_codecs.py#L356-L360) (5 LOC)

```python
def can_encode(self, *, value: Any) -> bool
```

**Explanation:** Check whether the value is an Open3D point cloud.

**Parameters:**
- `value`: `Any`

**Returns:** `bool` — Returns `is_open3d_point_cloud(value)`.

**Implementation Details:**
- Key calls: `is_open3d_point_cloud`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `robokudo.io.cas_view_codecs.ViewCodec.can_encode`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/io/cas_view_codecs.py:648 (CASViewCodecRegistry._find_encoder)`

#### `Open3DPointCloudCodec.encode`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/cas_view_codecs.py:L362-L370`](../../../../../../robokudo/src/robokudo/io/cas_view_codecs.py#L362-L370) (9 LOC)

```python
def encode(self, *, value: Any) -> ViewPayload
```

**Explanation:** Encode a point cloud as base64-encoded PCD data.

**Parameters:**
- `value`: `Any`

**Returns:** `ViewPayload` — Returns `ViewPayload(serializer_id=self.serializer_id, payload=encode_open3d_point_cloud_to_base64_pcd(value), type_name=_full_type_name(value))`.

**Implementation Details:**
- Key calls: `ViewPayload`, `encode_open3d_point_cloud_to_base64_pcd`, `_full_type_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.io.cas_view_codecs.ViewCodec.encode) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.io.cas_view_codecs.ViewCodec.encode`

#### `Open3DPointCloudCodec.decode`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/cas_view_codecs.py:L372-L376`](../../../../../../robokudo/src/robokudo/io/cas_view_codecs.py#L372-L376) (5 LOC)

```python
def decode(self, *, payload: ViewPayload, **kwargs: Any) -> Any
```

**Explanation:** Decode base64-encoded PCD data to an Open3D point cloud.

**Parameters:**
- `payload`: `ViewPayload` — The persisted payload.
- `**kwargs`: `Any` — The keyword arguments that resolve world entities the payload refers to.

**Returns:** `Any` — Returns `decode_open3d_point_cloud_from_base64_pcd(payload.payload)`.

**Implementation Details:**
- Key calls: `decode_open3d_point_cloud_from_base64_pcd`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.io.cas_view_codecs.ViewCodec.decode) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.io.cas_view_codecs.ViewCodec.decode`

### Class `StampedTransformCodec`

**Source:** [`robokudo/src/robokudo/io/cas_view_codecs.py:L379-L423`](../../../../../../robokudo/src/robokudo/io/cas_view_codecs.py#L379-L423) | **Bases:** `ViewCodec` | **Class references:** 1 prod, 0 test

Codec for RoboKudo `StampedTransform` values.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `serializer_id` | `str` | `'robokudo_stamped_transform_v1'` |  |

#### `StampedTransformCodec.can_encode`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/cas_view_codecs.py:L386-L390`](../../../../../../robokudo/src/robokudo/io/cas_view_codecs.py#L386-L390) (5 LOC)

```python
def can_encode(self, *, value: Any) -> bool
```

**Explanation:** Check whether the value is a `StampedTransform`.

**Parameters:**
- `value`: `Any`

**Returns:** `bool` — Returns `isinstance(value, StampedTransform)`.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `robokudo.io.cas_view_codecs.ViewCodec.can_encode`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/io/cas_view_codecs.py:648 (CASViewCodecRegistry._find_encoder)`

#### `StampedTransformCodec.encode`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/cas_view_codecs.py:L392-L409`](../../../../../../robokudo/src/robokudo/io/cas_view_codecs.py#L392-L409) (18 LOC)

```python
def encode(self, *, value: StampedTransform) -> ViewPayload
```

**Explanation:** Encode a `StampedTransform` into plain dictionary data.

**Parameters:**
- `value`: `StampedTransform`

**Returns:** `ViewPayload` — Returns `ViewPayload(serializer_id=self.serializer_id, payload={'rotation': list(value.rotation), 'translation': list(value.translation), 'frame': value.frame, 'child_frame': value.child_fr`.

**Implementation Details:**
- Key calls: `ViewPayload`, `list`, `int`, `_full_type_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.io.cas_view_codecs.ViewCodec.encode) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.io.cas_view_codecs.ViewCodec.encode`

#### `StampedTransformCodec.decode`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/cas_view_codecs.py:L411-L423`](../../../../../../robokudo/src/robokudo/io/cas_view_codecs.py#L411-L423) (13 LOC)

```python
def decode(self, *, payload: ViewPayload, **kwargs: Any) -> StampedTransform
```

**Explanation:** Decode plain dictionary data to a `StampedTransform`.

**Parameters:**
- `payload`: `ViewPayload` — The persisted payload.
- `**kwargs`: `Any` — The keyword arguments that resolve world entities the payload refers to.

**Returns:** `StampedTransform` — Returns `result`.

**Implementation Details:**
- Key calls: `int`, `StampedTransform`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.io.cas_view_codecs.ViewCodec.decode) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.io.cas_view_codecs.ViewCodec.decode`

### Class `HomogeneousTransformationMatrixCodec`

**Source:** [`robokudo/src/robokudo/io/cas_view_codecs.py:L426-L467`](../../../../../../robokudo/src/robokudo/io/cas_view_codecs.py#L426-L467) | **Bases:** `ViewCodec` | **Class references:** 1 prod, 0 test

Codec for SemDT homogeneous transformation matrices.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `serializer_id` | `str` | `'semdt_homogeneous_transform_v1'` |  |

#### `HomogeneousTransformationMatrixCodec.can_encode`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/cas_view_codecs.py:L433-L437`](../../../../../../robokudo/src/robokudo/io/cas_view_codecs.py#L433-L437) (5 LOC)

```python
def can_encode(self, *, value: Any) -> bool
```

**Explanation:** Check whether the value is a homogeneous transformation matrix.

**Parameters:**
- `value`: `Any`

**Returns:** `bool` — Returns `isinstance(value, HomogeneousTransformationMatrix)`.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `robokudo.io.cas_view_codecs.ViewCodec.can_encode`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/io/cas_view_codecs.py:648 (CASViewCodecRegistry._find_encoder)`

#### `HomogeneousTransformationMatrixCodec.encode`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/cas_view_codecs.py:L439-L459`](../../../../../../robokudo/src/robokudo/io/cas_view_codecs.py#L439-L459) (21 LOC)

```python
def encode(self, *, value: HomogeneousTransformationMatrix) -> ViewPayload
```

**Explanation:** Encode a transformation matrix with its native JSON representation.

**Parameters:**
- `value`: `HomogeneousTransformationMatrix`

**Returns:** `ViewPayload` — Returns `ViewPayload(serializer_id=self.serializer_id, payload=value.to_json(), type_name=_full_type_name(value), metadata={'reference_frame_name': str(value.reference_frame.name) if value.`.

**Implementation Details:**
- Key calls: `ViewPayload`, `value.to_json`, `_full_type_name`, `str`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.io.cas_view_codecs.ViewCodec.encode) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.io.cas_view_codecs.ViewCodec.encode`

#### `HomogeneousTransformationMatrixCodec.decode`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/cas_view_codecs.py:L461-L467`](../../../../../../robokudo/src/robokudo/io/cas_view_codecs.py#L461-L467) (7 LOC)

```python
def decode(self, *, payload: ViewPayload, **kwargs: Any) -> HomogeneousTransformationMatrix
```

**Explanation:** Decode matrix payload data, resolving its frames with `kwargs`.

**Parameters:**
- `payload`: `ViewPayload` — The persisted payload.
- `**kwargs`: `Any` — The keyword arguments that resolve world entities the payload refers to.

**Returns:** `HomogeneousTransformationMatrix` — Returns `HomogeneousTransformationMatrix.from_json(data=payload.payload, **kwargs)`.

**Implementation Details:**
- Key calls: `HomogeneousTransformationMatrix.from_json`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.io.cas_view_codecs.ViewCodec.decode) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.io.cas_view_codecs.ViewCodec.decode`

### Class `RecordedCameraObservation`

**Source:** [`robokudo/src/robokudo/io/cas_view_codecs.py:L472-L495`](../../../../../../robokudo/src/robokudo/io/cas_view_codecs.py#L472-L495) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Image calibration and optical pose linked to a recorded camera.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `camera_id` | `str` | *(required)* | Identifier of the semantic camera in the recorded world. |
| `effective_camera_model` | `PinholeCameraModel` | *(required)* | Projection model matching the recorded image. |
| `world_T_camera` | `HomogeneousTransformationMatrix \| None` | *(required)* | Sampled optical-frame pose in world coordinates. |
| `timestamp_nanoseconds` | `int` | *(required)* | Frame acquisition time in nanoseconds since the Unix epoch. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `CameraObservationCodec`

**Source:** [`robokudo/src/robokudo/io/cas_view_codecs.py:L499-L576`](../../../../../../robokudo/src/robokudo/io/cas_view_codecs.py#L499-L576) | **Bases:** `ViewCodec` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 6 test

Persist optical image observations linked to recorded cameras.

#### `CameraObservationCodec.serializer_id`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/cas_view_codecs.py:L505-L511`](../../../../../../robokudo/src/robokudo/io/cas_view_codecs.py#L505-L511) (7 LOC)

```python
@classproperty
def serializer_id(cls: type[CameraObservationCodec]) -> str
```

**Explanation:** Identifier of the recorded camera observation format.

**Returns:** `str` — Serialization identifier used by the codec registry.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 13, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/io/cas_view_codecs.py:533 (CameraObservationCodec.encode)`

#### `CameraObservationCodec.can_encode`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/cas_view_codecs.py:L513-L517`](../../../../../../robokudo/src/robokudo/io/cas_view_codecs.py#L513-L517) (5 LOC)

```python
def can_encode(self, *, value: Any) -> bool
```

**Explanation (Inherited from `robokudo.io.cas_view_codecs.ViewCodec.can_encode`):** Return `True` when this codec can encode `value`.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `value`: `Any`

**Returns:** `bool` — Whether *value* is a `CameraObservation`.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `robokudo.io.cas_view_codecs.ViewCodec.can_encode`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/io/cas_view_codecs.py:648 (CASViewCodecRegistry._find_encoder)`

#### `CameraObservationCodec.encode`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/cas_view_codecs.py:L519-L536`](../../../../../../robokudo/src/robokudo/io/cas_view_codecs.py#L519-L536) (18 LOC)

```python
def encode(self, *, value: CameraObservation) -> ViewPayload
```

**Explanation:** Record the optical pose and image calibration linked to the semantic camera.

**Parameters:**
- `value`: `CameraObservation` — Camera observation to persist.

**Returns:** `ViewPayload` — Serialized observation linked to its semantic camera.

**Implementation Details:**
- Key calls: `ViewPayload`, `DataclassJSONSerializer.to_json`, `_full_type_name`, `RecordedCameraObservation`, `str`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.io.cas_view_codecs.ViewCodec.encode) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `robokudo.io.cas_view_codecs.ViewCodec.encode`
- Test references: `test/robokudo_test/test_camera_observation.py:275 (test_decoded_observation_rejects_invalid_pose_frames)`, `test/robokudo_test/test_raytracer_optical_observation.py:235 (test_optical_observation_roundtrip_preserves_root_pose)`

#### `CameraObservationCodec.decode`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/cas_view_codecs.py:L538-L546`](../../../../../../robokudo/src/robokudo/io/cas_view_codecs.py#L538-L546) (9 LOC)

```python
def decode(self, *, payload: ViewPayload, **kwargs: Any) -> CameraObservation
```

**Explanation:** Restore the observation against the entity tracker that the keyword arguments
carry; see `decode_with_tracker`.

**Parameters:**
- `payload`: `ViewPayload` — The persisted payload.
- `**kwargs`: `Any` — The keyword arguments that resolve world entities the payload refers to.

**Returns:** `CameraObservation` — Returns `self.decode_with_tracker(payload=payload, tracker=WorldEntityWithIDKwargsTracker.from_kwargs(from_json_kwargs=kwargs))`.

**Implementation Details:**
- Key calls: `self.decode_with_tracker`, `WorldEntityWithIDKwargsTracker.from_kwargs`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.io.cas_view_codecs.ViewCodec.decode) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.io.cas_view_codecs.ViewCodec.decode`

#### `CameraObservationCodec.decode_with_tracker`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/cas_view_codecs.py:L548-L576`](../../../../../../robokudo/src/robokudo/io/cas_view_codecs.py#L548-L576) (29 LOC)

```python
def decode_with_tracker(self, *, payload: ViewPayload, tracker: WorldEntityWithIDKwargsTracker) -> CameraObservation
```

**Explanation:** Deserializes a stored `ViewPayload` into a `RecordedCameraObservation` via `DataclassJSONSerializer.from_json` using `tracker.create_kwargs()`, resolves the referenced `Camera` semantic entity by UUID from `tracker` (raising `InvalidCameraObservation` if the resolved entity is not a `Camera` or lacks a `PinholeCameraModel`), and returns the reconstructed `CameraObservation`.

**Contract (Docstring):** Restore the observation against a recorded world's entity tracker.

**Parameters:**
- `payload`: `ViewPayload` — Serialized optical image observation.
- `tracker`: `WorldEntityWithIDKwargsTracker` — Entity tracker resolving the recorded camera and pose frames.

**Returns:** `CameraObservation` — Observation referencing the tracked semantic camera.

**Implementation Details:**
- Key calls: `CameraObservation`, `isinstance`, `InvalidCameraObservation`, `tracker.get`, `UUID`, `DataclassJSONSerializer.from_json`, `tracker.create_kwargs`
- Raises: `InvalidCameraObservation` (If the recorded camera or model is invalid.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 3)
- Intra-package callers: `robokudo/src/robokudo/io/cas_view_codecs.py:543 (CameraObservationCodec.decode)`, `robokudo/src/robokudo/io/storage_reader_interface.py:149 (StorageReaderInterface._restore_sensor_world)`
- Test references: `test/robokudo_test/test_camera_observation.py:289 (test_decoded_observation_rejects_invalid_pose_frames)`, `test/robokudo_test/test_camera_replay.py:196 (test_full_snapshot_replays_only_camera_context)`, `test/robokudo_test/test_raytracer_optical_observation.py:234 (test_optical_observation_roundtrip_preserves_root_pose)`

### Class `KrroodCodec`

**Source:** [`robokudo/src/robokudo/io/cas_view_codecs.py:L579-L611`](../../../../../../robokudo/src/robokudo/io/cas_view_codecs.py#L579-L611) | **Bases:** `ViewCodec` | **Class references:** 1 prod, 2 test

Codec that delegates serialization to KRROOD.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `serializer_id` | `str` | `'krrood_json_v1'` |  |

#### `KrroodCodec.can_encode`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/cas_view_codecs.py:L586-L594`](../../../../../../robokudo/src/robokudo/io/cas_view_codecs.py#L586-L594) (9 LOC)

```python
def can_encode(self, *, value: Any) -> bool
```

**Explanation:** Probe whether KRROOD can serialize the given value.

**Parameters:**
- `value`: `Any`

**Returns:** `bool`

**Implementation Details:**
- Key calls: `krrood_to_json`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `robokudo.io.cas_view_codecs.ViewCodec.can_encode`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/io/cas_view_codecs.py:648 (CASViewCodecRegistry._find_encoder)`

#### `KrroodCodec.encode`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/cas_view_codecs.py:L596-L604`](../../../../../../robokudo/src/robokudo/io/cas_view_codecs.py#L596-L604) (9 LOC)

```python
def encode(self, *, value: Any) -> ViewPayload
```

**Explanation:** Encode a value using KRROOD JSON serialization.

**Parameters:**
- `value`: `Any`

**Returns:** `ViewPayload` — Returns `ViewPayload(serializer_id=self.serializer_id, payload=krrood_to_json(value), type_name=_full_type_name(value))`.

**Implementation Details:**
- Key calls: `ViewPayload`, `krrood_to_json`, `_full_type_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.io.cas_view_codecs.ViewCodec.encode) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `robokudo.io.cas_view_codecs.ViewCodec.encode`
- Test references: `test/robokudo_test/test_cas_view_codecs.py:219 (test_krrood_codec_resolves_world_entities_against_the_given_world)`

#### `KrroodCodec.decode`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/cas_view_codecs.py:L606-L611`](../../../../../../robokudo/src/robokudo/io/cas_view_codecs.py#L606-L611) (6 LOC)

```python
def decode(self, *, payload: ViewPayload, **kwargs: Any) -> Any
```

**Explanation:** Decode a value using KRROOD JSON deserialization, resolving the world entities
it refers to with `kwargs`.

**Parameters:**
- `payload`: `ViewPayload` — The persisted payload.
- `**kwargs`: `Any` — The keyword arguments that resolve world entities the payload refers to.

**Returns:** `Any` — Returns `krrood_from_json(payload.payload, **kwargs)`.

**Implementation Details:**
- Key calls: `krrood_from_json`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.io.cas_view_codecs.ViewCodec.decode) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `robokudo.io.cas_view_codecs.ViewCodec.decode`
- Test references: `test/robokudo_test/test_cas_view_codecs.py:218 (test_krrood_codec_resolves_world_entities_against_the_given_world)`

### Class `CASViewCodecRegistry`

**Source:** [`robokudo/src/robokudo/io/cas_view_codecs.py:L615-L724`](../../../../../../robokudo/src/robokudo/io/cas_view_codecs.py#L615-L724) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 8 test

Registry that routes CAS views to matching codecs.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `codecs` | `list[ViewCodec]` | `field(default_factory=list)` |  |

#### `CASViewCodecRegistry.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`robokudo/src/robokudo/io/cas_view_codecs.py:L622-L641`](../../../../../../robokudo/src/robokudo/io/cas_view_codecs.py#L622-L641) (20 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Initialize a default codec order when no codecs are provided.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.codecs.extend`, `TupleCodec`, `BytesCodec`, `NumpyCodec`, `Open3DPointCloudCodec`, `StampedTransformCodec`, `CameraObservationCodec`, `HomogeneousTransformationMatrixCodec`, `RosMessageCodec`, `KrroodCodec` (+1 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `CASViewCodecRegistry._find_encoder`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/cas_view_codecs.py:L643-L650`](../../../../../../robokudo/src/robokudo/io/cas_view_codecs.py#L643-L650) (8 LOC)

```python
def _find_encoder(self, *, value: Any) -> ViewCodec | None
```

**Explanation:** Return the first registered codec that can encode `value`.

**Parameters:**
- `value`: `Any`

**Returns:** `ViewCodec | None`

**Implementation Details:**
- Key calls: `codec.can_encode`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/io/cas_view_codecs.py:675 (CASViewCodecRegistry.encode_view)`

#### `CASViewCodecRegistry._find_decoder`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/cas_view_codecs.py:L652-L659`](../../../../../../robokudo/src/robokudo/io/cas_view_codecs.py#L652-L659) (8 LOC)

```python
def _find_decoder(self, *, serializer_id: str) -> ViewCodec
```

**Explanation:** Return the codec registered for a serializer identifier.

**Parameters:**
- `serializer_id`: `str`

**Returns:** `ViewCodec` — Returns `codec`.

**Implementation Details:**
- Key calls: `UnknownViewSerializer`
- Raises: `UnknownViewSerializer`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/io/cas_view_codecs.py:694 (CASViewCodecRegistry.decode_view)`

#### `CASViewCodecRegistry.encode_view`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/cas_view_codecs.py:L661-L680`](../../../../../../robokudo/src/robokudo/io/cas_view_codecs.py#L661-L680) (20 LOC)

```python
def encode_view(self, *, view_name: str, value: Any, strict: bool=True) -> dict[str, Any] | None
```

**Explanation:** Encode a single CAS view into a storage document.

**Parameters:**
- `view_name`: `str` — Name identifying the view in the stored document.
- `value`: `Any` — View contents to serialize.
- `strict`: `bool` = `True` — Whether a missing codec raises an exception instead of skipping the view.

**Returns:** `dict[str, Any] | None` — Encoded view document, or `None` if skipped without a matching codec.

**Implementation Details:**
- Key calls: `codec.encode(value=value).to_document`, `codec.encode`, `CASViewCodecMissing`, `type`, `self._find_encoder`
- Raises: `CASViewCodecMissing` (If no codec accepts the value and strict mode is enabled.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 5)
- Intra-package callers: `robokudo/src/robokudo/io/cas_view_codecs.py:705 (CASViewCodecRegistry.encode_views)`
- Test references: `test/robokudo_test/test_cas_view_codecs.py:43 (test_bytes_codec_roundtrip)`, `test/robokudo_test/test_cas_view_codecs.py:59 (test_ros_message_codec_roundtrip)`, `test/robokudo_test/test_cas_view_codecs.py:83 (test_stamped_transform_codec_roundtrip)`, `test/robokudo_test/test_cas_view_codecs.py:134 (test_camera_observation_codec_resolves_camera_and_preserves_pose_state)`, `test/robokudo_test/test_cas_view_codecs.py:161 (test_color_to_depth_ratio_roundtrip)`

#### `CASViewCodecRegistry.decode_view`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/cas_view_codecs.py:L682-L695`](../../../../../../robokudo/src/robokudo/io/cas_view_codecs.py#L682-L695) (14 LOC)

```python
def decode_view(self, *, document: dict[str, Any], **kwargs: Any) -> tuple[str, Any]
```

**Explanation:** Decode a single storage document into one CAS view.

**Parameters:**
- `document`: `dict[str, Any]` — The storage document.
- `**kwargs`: `Any` — The keyword arguments that resolve world entities the view refers to.

**Returns:** `tuple[str, Any]` — Returns `(view_name, codec.decode(payload=payload, **kwargs))`.

**Implementation Details:**
- Key calls: `codec.decode`, `self._find_decoder`, `ViewPayload.from_document`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 7)
- Intra-package callers: `robokudo/src/robokudo/io/cas_view_codecs.py:722 (CASViewCodecRegistry.decode_views)`
- Test references: `test/robokudo_test/test_cas_view_codecs.py:47 (test_bytes_codec_roundtrip)`, `test/robokudo_test/test_cas_view_codecs.py:63 (test_ros_message_codec_roundtrip)`, `test/robokudo_test/test_cas_view_codecs.py:87 (test_stamped_transform_codec_roundtrip)`, `test/robokudo_test/test_cas_view_codecs.py:135 (test_camera_observation_codec_resolves_camera_and_preserves_pose_state)`, `test/robokudo_test/test_cas_view_codecs.py:163 (test_color_to_depth_ratio_roundtrip)` (+2 more)

#### `CASViewCodecRegistry.encode_views`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`robokudo/src/robokudo/io/cas_view_codecs.py:L697-L708`](../../../../../../robokudo/src/robokudo/io/cas_view_codecs.py#L697-L708) (12 LOC)

```python
def encode_views(self, *, views: dict[str, Any], strict: bool=True) -> list[dict[str, Any]]
```

**Explanation:** Encode multiple CAS views into storage documents.

**Parameters:**
- `views`: `dict[str, Any]`
- `strict`: `bool` = `True`

**Returns:** `list[dict[str, Any]]` — Returns `documents`.

**Implementation Details:**
- Key calls: `views.items`, `self.encode_view`, `documents.append`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `CASViewCodecRegistry.decode_views`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`robokudo/src/robokudo/io/cas_view_codecs.py:L710-L724`](../../../../../../robokudo/src/robokudo/io/cas_view_codecs.py#L710-L724) (15 LOC)

```python
def decode_views(self, *, documents: Iterable[dict[str, Any]], **kwargs: Any) -> dict[str, Any]
```

**Explanation:** Decode storage documents into CAS view values.

**Parameters:**
- `documents`: `Iterable[dict[str, Any]]` — The storage documents.
- `**kwargs`: `Any` — The keyword arguments that resolve world entities the views refer to.

**Returns:** `dict[str, Any]` — Returns `result`.

**Implementation Details:**
- Key calls: `self.decode_view`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
