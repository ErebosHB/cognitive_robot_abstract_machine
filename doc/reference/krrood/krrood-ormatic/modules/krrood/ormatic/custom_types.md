[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-ormatic`)](../../../README.md)

# Module `krrood.ormatic.custom_types`

- **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py) (478 lines)
- **Package / Subpackage:** `krrood/krrood-ormatic`
- **Definitions:** 30 classes, 0 top-level functions, 20 total functions/methods (5 active, 0 test-only, 15 unreferenced)

## Overview

Provides SQLAlchemy `TypeDecorator` implementations for Python and NumPy types that lack native SQL column representations. Builds on generic `ValueType[T]`, `TextValueType[T]`, and `NumpyScalarType[T]` bases to implement serializers for `type` (`TypeType`), polymorphic `Enum`s (`PolymorphicEnumType`), raw `JSONData` (`JSONDataType`), UTC-normalized `datetime` (`DateTimeType`), IANA `ZoneInfo`, `Fraction`, `complex`, `Path`, IPv4/IPv6 addresses and networks, `bytearray`, raw float64 or `.npy`-encoded `np.ndarray` (`NumpyType`, `NumpyArrayType`), NumPy scalar types, and `np.datetime64`.

## Contents

- **Classes:** [`ValueType`](#class-valuetype) (2 methods), [`TextValueType`](#class-textvaluetype) (2 methods), [`NumpyScalarType`](#class-numpyscalartype) (2 methods), [`TypeType`](#class-typetype) (2 methods), [`PolymorphicEnumType`](#class-polymorphicenumtype) (2 methods), [`JSONDataType`](#class-jsondatatype) (2 methods), [`DateTimeType`](#class-datetimetype) (1 methods), [`ZoneInfoType`](#class-zoneinfotype) (1 methods), [`FractionType`](#class-fractiontype) (0 methods), [`ComplexType`](#class-complextype) (0 methods), [`PathType`](#class-pathtype) (0 methods), [`IPv4AddressType`](#class-ipv4addresstype) (0 methods), [`IPv6AddressType`](#class-ipv6addresstype) (0 methods), [`IPv4NetworkType`](#class-ipv4networktype) (0 methods), [`IPv6NetworkType`](#class-ipv6networktype) (0 methods), [`ByteArrayType`](#class-bytearraytype) (2 methods), [`NumpyType`](#class-numpytype) (2 methods), [`NumpyArrayType`](#class-numpyarraytype) (2 methods), [`NumpyFloat16Type`](#class-numpyfloat16type) (0 methods), [`NumpyFloat32Type`](#class-numpyfloat32type) (0 methods), [`NumpyFloat64Type`](#class-numpyfloat64type) (0 methods), [`NumpyInt8Type`](#class-numpyint8type) (0 methods), [`NumpyInt16Type`](#class-numpyint16type) (0 methods), [`NumpyInt32Type`](#class-numpyint32type) (0 methods), [`NumpyInt64Type`](#class-numpyint64type) (0 methods), [`NumpyUInt8Type`](#class-numpyuint8type) (0 methods), [`NumpyUInt16Type`](#class-numpyuint16type) (0 methods), [`NumpyUInt32Type`](#class-numpyuint32type) (0 methods), [`NumpyBoolType`](#class-numpybooltype) (0 methods), [`Datetime64Type`](#class-datetime64type) (0 methods)

## Classes

### Class `ValueType`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:L29-L61`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py#L29-L61) | **Bases:** `TypeDecorator`, `Generic[T]` | **Class references:** 9 prod, 0 test

Column type for values of the Python type bound to its type parameter.

> **Note:** Concrete subclasses must set `cache_ok` themselves, as SQLAlchemy only
    reads it from the class that is used as the column type.

> **Note:** This cannot use
    `krrood.patterns.subclass_safe_generic.SubClassSafeGeneric`: as a
    dataclass it makes instances unhashable, which SQLAlchemy requires them to be.

#### `ValueType.python_type`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:L48-L52`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py#L48-L52) (5 LOC)

```python
@property
def python_type(self) -> type[T]
```

**Explanation:** Read-only property returning `self.bound_type()`.

**Returns:** `type[T]` — The type of the values this column holds.

**Implementation Details:**
- Key calls: `self.bound_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 3, tests: 6)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:80 (TextValueType.process_result_value)`, `krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:96 (NumpyScalarType.process_result_value)`
- Test references: `test/krrood_test/test_ormatic/test_default_type_mappings.py:250 (test_default_type_mapping_is_used_when_none_is_given)`, `test/krrood_test/test_ormatic/test_utils.py:91 (test_krrood_custom_types_report_their_python_type)`, `test/krrood_test/test_ormatic/test_utils.py:92 (test_krrood_custom_types_report_their_python_type)`, `test/krrood_test/test_ormatic/test_utils.py:93 (test_krrood_custom_types_report_their_python_type)`, `test/krrood_test/test_ormatic/test_utils.py:94 (test_krrood_custom_types_report_their_python_type)` (+1 more)

#### `ValueType.bound_type`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:L56-L61`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py#L56-L61) (6 LOC)

```python
@classmethod
@cache
def bound_type(cls) -> type[T]
```

**Explanation:** Implementation defined in source.

**Returns:** `type[T]` — The type bound to the type parameter of this class, looked up once per class since it is read for every value that is loaded.

**Implementation Details:**
- Key calls: `get_generic_type_parameters`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:52 (ValueType.python_type)`

### Class `TextValueType`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:L64-L80`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py#L64-L80) | **Bases:** `ValueType[T]` | **Class references:** 9 prod, 0 test

Column type for values that are stored as their text form and rebuilt by calling
their type on that text.

#### `TextValueType.process_bind_param`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:L72-L75`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py#L72-L75) (4 LOC)

```python
def process_bind_param(self, value: T | None, dialect: Dialect) -> str | None
```

**Explanation:** SQLAlchemy `TypeDecorator` bind hook that serializes a Python value of bound type `T` to its string representation via `str(value)`, passing `None` through unchanged. Invoked automatically by SQLAlchemy when binding parameters for text-backed types such as `PathType`, `FractionType`, `ComplexType`, `ZoneInfoType`, IP address/network types, and `Datetime64Type`.

**Parameters:**
- `value`: `T | None`
- `dialect`: `Dialect`

**Returns:** `str | None`

**Implementation Details:**
- Key calls: `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.ormatic.custom_types.ZoneInfoType.process_bind_param`
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:219 (ZoneInfoType.process_bind_param)`

#### `TextValueType.process_result_value`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:L77-L80`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py#L77-L80) (4 LOC)

```python
def process_result_value(self, value: str | None, dialect: Dialect) -> T | None
```

**Explanation:** SQLAlchemy `TypeDecorator` result hook that reconstructs a Python value of `self.python_type` by calling `self.python_type(value)` on the non-null text read from the database. Dynamically dispatched by SQLAlchemy during row hydration (appearing unreferenced statically).

**Parameters:**
- `value`: `str | None`
- `dialect`: `Dialect`

**Returns:** `T | None`

**Implementation Details:**
- Key calls: `self.python_type`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `NumpyScalarType`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:L83-L96`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py#L83-L96) | **Bases:** `ValueType[T]` | **Class references:** 11 prod, 0 test

Column type for numpy scalars, stored as the matching Python scalar.

#### `NumpyScalarType.process_bind_param`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:L88-L91`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py#L88-L91) (4 LOC)

```python
def process_bind_param(self, value: T | None, dialect: Dialect) -> Any
```

**Explanation:** SQLAlchemy `TypeDecorator` bind hook that converts a NumPy scalar (`np.float32`, `np.int64`, `np.bool_`, etc.) into a DBAPI-compatible native Python scalar via `value.item()`, preserving `None`. Dispatched dynamically by SQLAlchemy during statement parameter binding.

**Parameters:**
- `value`: `T | None`
- `dialect`: `Dialect`

**Returns:** `Any`

**Implementation Details:**
- Key calls: `value.item`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `NumpyScalarType.process_result_value`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:L93-L96`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py#L93-L96) (4 LOC)

```python
def process_result_value(self, value: Any, dialect: Dialect) -> T | None
```

**Explanation:** SQLAlchemy `TypeDecorator` result hook that wraps a non-null native Python scalar returned by the database driver back into its bound NumPy scalar class `self.python_type(value)`. Dispatched dynamically by SQLAlchemy during result-row materialization.

**Parameters:**
- `value`: `Any`
- `dialect`: `Dialect`

**Returns:** `T | None`

**Implementation Details:**
- Key calls: `self.python_type`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `TypeType`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:L102-L119`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py#L102-L119) | **Bases:** `ValueType[type]` | **Class references:** 3 prod, 2 test

Type that casts fields that are of type `type` to their class name on serialization
and converts the name to the class itself through the globals on load.

#### `TypeType.process_bind_param`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:L111-L114`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py#L111-L114) (4 LOC)

```python
def process_bind_param(self, value: type | None, dialect: Dialect) -> str | None
```

**Explanation:** SQLAlchemy `TypeDecorator` bind hook that converts a Python class object `type` into its fully qualified `'module.ClassName'` string using `krrood.utils.module_and_class_name`, passing `None` through unchanged. Dispatched dynamically by SQLAlchemy when persisting class-valued fields.

**Parameters:**
- `value`: `type | None`
- `dialect`: `Dialect`

**Returns:** `str | None`

**Implementation Details:**
- Key calls: `module_and_class_name`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `TypeType.process_result_value`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:L116-L119`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py#L116-L119) (4 LOC)

```python
def process_result_value(self, value: impl, dialect: Dialect) -> type | None
```

**Explanation:** SQLAlchemy `TypeDecorator` result hook that resolves a stored fully qualified class name string back to the live Python `type` object via `krrood.utils.resolve_class_from_full_name`, returning `None` for SQL `NULL`. Dispatched dynamically by SQLAlchemy on query load.

**Parameters:**
- `value`: `impl`
- `dialect`: `Dialect`

**Returns:** `type | None`

**Implementation Details:**
- Key calls: `resolve_class_from_full_name`, `str`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `PolymorphicEnumType`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:L122-L151`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py#L122-L151) | **Bases:** `ValueType[enum.Enum]` | **Class references:** 2 prod, 5 test

Custom type for storing polymorphic enums by their full path and member name.

#### `PolymorphicEnumType.process_bind_param`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:L130-L136`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py#L130-L136) (7 LOC)

```python
def process_bind_param(self, value: enum.Enum | None, dialect: Dialect) -> str | None
```

**Explanation:** SQLAlchemy `TypeDecorator` bind hook that serializes any `enum.Enum` member as `'module.ClassName.MEMBER_NAME'` so polymorphic columns holding members of multiple enum subclasses round-trip unambiguously. Dispatched dynamically by SQLAlchemy during parameter binding.

**Parameters:**
- `value`: `enum.Enum | None`
- `dialect`: `Dialect`

**Returns:** `str | None`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `PolymorphicEnumType.process_result_value`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:L138-L151`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py#L138-L151) (14 LOC)

```python
def process_result_value(self, value: str | None, dialect: Dialect) -> enum.Enum | None
```

**Explanation:** SQLAlchemy `TypeDecorator` result hook that splits a stored `'module.ClassName.MEMBER_NAME'` string via `rsplit('.', 2)`, dynamically imports the module with `importlib.import_module`, looks up the enum class, and returns `enum_class[member_name]`. Dispatched dynamically by SQLAlchemy when hydrating enum columns.

**Parameters:**
- `value`: `str | None`
- `dialect`: `Dialect`

**Returns:** `enum.Enum | None`

**Implementation Details:**
- Key calls: `getattr`, `importlib.import_module`, `value.rsplit`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `JSONDataType`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:L154-L180`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py#L154-L180) | **Bases:** `ValueType[JSONData]` | **Class references:** 2 prod, 2 test

Type decorator for JSONData that stores JSON without automatic deserialization.

Unlike regular JSON columns which use the engine's custom json_deserializer (that
calls from_json()), this type keeps the data as raw JSON dictionaries/lists. This is
necessary for fields that should be deserialized later in application code.

#### `JSONDataType.process_bind_param`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:L166-L172`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py#L166-L172) (7 LOC)

```python
def process_bind_param(self, value: JSONData | None, dialect: Dialect)
```

**Explanation:** Store the value as-is (already JSON-serializable).

**Parameters:**
- `value`: `JSONData | None`
- `dialect`: `Dialect`

**Implementation Details:**
- Key calls: `json.dumps`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `JSONDataType.process_result_value`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:L174-L180`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py#L174-L180) (7 LOC)

```python
def process_result_value(self, value: impl, dialect: Dialect)
```

**Explanation:** Return the value as-is (raw JSON, not deserialized).

**Parameters:**
- `value`: `impl`
- `dialect`: `Dialect`

**Implementation Details:**
- Key calls: `json.loads`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `DateTimeType`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:L186-L203`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py#L186-L203) | **Bases:** `ValueType[datetime.datetime]` | **Class references:** 2 prod, 0 test

Column type for points in time that stores timezone-aware values as the same instant
in UTC.

> **Note:** Databases without timezone support, such as SQLite, return those values as
    naive datetimes in UTC.

#### `DateTimeType.process_bind_param`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:L198-L203`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py#L198-L203) (6 LOC)

```python
def process_bind_param(self, value: datetime.datetime | None, dialect: Dialect) -> datetime.datetime | None
```

**Explanation:** SQLAlchemy `TypeDecorator` bind hook for `datetime.datetime` columns that normalizes timezone-aware datetimes to UTC via `value.astimezone(datetime.timezone.utc)` while passing `None` and naive datetimes through unchanged. Ensures consistent instant storage across backends with and without native timezone columns.

**Parameters:**
- `value`: `datetime.datetime | None`
- `dialect`: `Dialect`

**Returns:** `datetime.datetime | None`

**Implementation Details:**
- Key calls: `value.astimezone`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `ZoneInfoType`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:L206-L219`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py#L206-L219) | **Bases:** `TextValueType[zoneinfo.ZoneInfo]` | **Class references:** 2 prod, 2 test

Column type for IANA timezones, stored by their key.

#### `ZoneInfoType.process_bind_param`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:L214-L219`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py#L214-L219) (6 LOC)

```python
def process_bind_param(self, value: zoneinfo.ZoneInfo | None, dialect: Dialect) -> str | None
```

**Explanation:** Overrides `TextValueType.process_bind_param` for `zoneinfo.ZoneInfo` columns to guard against file-loaded timezones that lack an IANA key. Raises `ZoneInfoWithoutKey` if `value.key is None`, and otherwise delegates to `super().process_bind_param` to store the timezone key string.

**Parameters:**
- `value`: `zoneinfo.ZoneInfo | None`
- `dialect`: `Dialect`

**Returns:** `str | None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().process_bind_param`, `super`, `ZoneInfoWithoutKey`
- Raises: `ZoneInfoWithoutKey`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ormatic.custom_types.TextValueType.process_bind_param) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.ormatic.custom_types.TextValueType.process_bind_param`
- Test references: `test/krrood_test/test_ormatic/test_default_type_mappings.py:223 (test_zone_info_without_a_key_is_rejected)`

### Class `FractionType`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:L225-L230`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py#L225-L230) | **Bases:** `TextValueType[fractions.Fraction]` | **Class references:** 2 prod, 0 test

Column type for rational numbers, stored as text such as `1/3`.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ComplexType`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:L233-L238`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py#L233-L238) | **Bases:** `TextValueType[complex]` | **Class references:** 2 prod, 0 test

Column type for complex numbers, stored as text such as `(1.5-2j)`.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PathType`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:L244-L249`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py#L244-L249) | **Bases:** `TextValueType[pathlib.Path]` | **Class references:** 2 prod, 2 test

Type decorator for pathlib.Path objects.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `IPv4AddressType`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:L252-L258`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py#L252-L258) | **Bases:** `TextValueType[ipaddress.IPv4Address]` | **Class references:** 2 prod, 0 test

Column type for IPv4 addresses.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `IPv6AddressType`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:L261-L267`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py#L261-L267) | **Bases:** `TextValueType[ipaddress.IPv6Address]` | **Class references:** 2 prod, 0 test

Column type for IPv6 addresses.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `IPv4NetworkType`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:L270-L276`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py#L270-L276) | **Bases:** `TextValueType[ipaddress.IPv4Network]` | **Class references:** 2 prod, 0 test

Column type for IPv4 networks, stored in CIDR notation.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `IPv6NetworkType`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:L279-L285`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py#L279-L285) | **Bases:** `TextValueType[ipaddress.IPv6Network]` | **Class references:** 2 prod, 0 test

Column type for IPv6 networks, stored in CIDR notation.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ByteArrayType`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:L291-L311`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py#L291-L311) | **Bases:** `ValueType[bytearray]` | **Class references:** 2 prod, 0 test

Column type for mutable byte sequences.

#### `ByteArrayType.process_bind_param`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:L299-L304`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py#L299-L304) (6 LOC)

```python
def process_bind_param(self, value: bytearray | None, dialect: Dialect) -> bytes | None
```

**Explanation:** SQLAlchemy `TypeDecorator` bind hook that converts a mutable `bytearray` into an immutable `bytes` object for `LargeBinary` storage, passing `None` through unchanged. Dispatched dynamically by SQLAlchemy.

**Parameters:**
- `value`: `bytearray | None`
- `dialect`: `Dialect`

**Returns:** `bytes | None`

**Implementation Details:**
- Key calls: `bytes`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ByteArrayType.process_result_value`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:L306-L311`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py#L306-L311) (6 LOC)

```python
def process_result_value(self, value: bytes | None, dialect: Dialect) -> bytearray | None
```

**Explanation:** SQLAlchemy `TypeDecorator` result hook that converts non-null `bytes` read from a `LargeBinary` column back into a mutable `bytearray(value)`. Dispatched dynamically by SQLAlchemy on row load.

**Parameters:**
- `value`: `bytes | None`
- `dialect`: `Dialect`

**Returns:** `bytearray | None`

**Implementation Details:**
- Key calls: `bytearray`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `NumpyType`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:L317-L341`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py#L317-L341) | **Bases:** `ValueType[np.ndarray]` | **Class references:** 6 prod, 5 test

Type decorator for numpy arrays, stored as raw float64 bytes.

> **Note:** The shape is not stored, so arrays are read back as one-dimensional.
    `NumpyArrayType` keeps the shape and dtype.

#### `NumpyType.process_bind_param`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:L328-L334`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py#L328-L334) (7 LOC)

```python
def process_bind_param(self, value: np.ndarray | None, dialect: Dialect) -> bytes | None
```

**Explanation:** Legacy SQLAlchemy `TypeDecorator` bind hook that casts an `np.ndarray` to C-contiguous `np.float64` via `np.asarray(value, dtype=np.float64)` and serializes raw bytes with `tobytes(order='C')` without storing shape metadata. Superseded for general arrays by `NumpyArrayType`.

**Parameters:**
- `value`: `np.ndarray | None`
- `dialect`: `Dialect`

**Returns:** `bytes | None`

**Implementation Details:**
- Key calls: `array.tobytes`, `np.asarray`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `NumpyType.process_result_value`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:L336-L341`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py#L336-L341) (6 LOC)

```python
def process_result_value(self, value: bytes | None, dialect: Dialect) -> np.ndarray | None
```

**Explanation:** Legacy SQLAlchemy `TypeDecorator` result hook that reconstructs a 1-D `np.float64` array from raw database bytes using `np.frombuffer(value, dtype=np.float64)`, returning `None` for SQL `NULL`. Dispatched dynamically by SQLAlchemy.

**Parameters:**
- `value`: `bytes | None`
- `dialect`: `Dialect`

**Returns:** `np.ndarray | None`

**Implementation Details:**
- Key calls: `np.frombuffer`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `NumpyArrayType`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:L344-L369`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py#L344-L369) | **Bases:** `ValueType[np.ndarray]` | **Class references:** 4 prod, 0 test

Column type for numpy arrays, stored in the `.npy` format so that their shape and
dtype are kept.

> **Note:** Arrays of Python objects cannot be stored.

#### `NumpyArrayType.process_bind_param`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:L355-L362`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py#L355-L362) (8 LOC)

```python
def process_bind_param(self, value: np.ndarray | None, dialect: Dialect) -> bytes | None
```

**Explanation:** SQLAlchemy `TypeDecorator` bind hook that serializes an `np.ndarray` into an in-memory `.npy` binary buffer using `np.save(buffer, value, allow_pickle=False)` and returns `buffer.getvalue()`. Preserves exact array shape and dtype while rejecting pickled Python object arrays for safety.

**Parameters:**
- `value`: `np.ndarray | None`
- `dialect`: `Dialect`

**Returns:** `bytes | None`

**Implementation Details:**
- Key calls: `buffer.getvalue`, `np.save`, `io.BytesIO`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.orm.custom_types.BackendArrayType.process_bind_param`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/orm/custom_types.py:39 (BackendArrayType.process_bind_param)`

#### `NumpyArrayType.process_result_value`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:L364-L369`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py#L364-L369) (6 LOC)

```python
def process_result_value(self, value: bytes | None, dialect: Dialect) -> np.ndarray | None
```

**Explanation:** SQLAlchemy `TypeDecorator` result hook that loads a `.npy` byte payload back into an `np.ndarray` with its original shape and dtype via `np.load(io.BytesIO(value), allow_pickle=False)`, passing `None` through unchanged. Dispatched dynamically by SQLAlchemy.

**Parameters:**
- `value`: `bytes | None`
- `dialect`: `Dialect`

**Returns:** `np.ndarray | None`

**Implementation Details:**
- Key calls: `np.load`, `io.BytesIO`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `NumpyFloat16Type`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:L372-L378`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py#L372-L378) | **Bases:** `NumpyScalarType[np.float16]` | **Class references:** 2 prod, 0 test

Column type for numpy half precision floats.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `NumpyFloat32Type`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:L381-L387`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py#L381-L387) | **Bases:** `NumpyScalarType[np.float32]` | **Class references:** 2 prod, 0 test

Column type for numpy single precision floats.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `NumpyFloat64Type`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:L390-L396`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py#L390-L396) | **Bases:** `NumpyScalarType[np.float64]` | **Class references:** 2 prod, 0 test

Column type for numpy double precision floats.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `NumpyInt8Type`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:L399-L405`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py#L399-L405) | **Bases:** `NumpyScalarType[np.int8]` | **Class references:** 2 prod, 0 test

Column type for numpy 8 bit integers.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `NumpyInt16Type`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:L408-L414`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py#L408-L414) | **Bases:** `NumpyScalarType[np.int16]` | **Class references:** 2 prod, 0 test

Column type for numpy 16 bit integers.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `NumpyInt32Type`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:L417-L423`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py#L417-L423) | **Bases:** `NumpyScalarType[np.int32]` | **Class references:** 2 prod, 0 test

Column type for numpy 32 bit integers.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `NumpyInt64Type`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:L426-L432`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py#L426-L432) | **Bases:** `NumpyScalarType[np.int64]` | **Class references:** 2 prod, 0 test

Column type for numpy 64 bit integers.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `NumpyUInt8Type`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:L435-L441`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py#L435-L441) | **Bases:** `NumpyScalarType[np.uint8]` | **Class references:** 2 prod, 0 test

Column type for numpy 8 bit unsigned integers.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `NumpyUInt16Type`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:L444-L450`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py#L444-L450) | **Bases:** `NumpyScalarType[np.uint16]` | **Class references:** 2 prod, 0 test

Column type for numpy 16 bit unsigned integers.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `NumpyUInt32Type`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:L453-L459`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py#L453-L459) | **Bases:** `NumpyScalarType[np.uint32]` | **Class references:** 2 prod, 0 test

Column type for numpy 32 bit unsigned integers, which need a 64 bit column.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `NumpyBoolType`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:L462-L468`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py#L462-L468) | **Bases:** `NumpyScalarType[np.bool_]` | **Class references:** 2 prod, 0 test

Column type for numpy booleans.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Datetime64Type`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py:L471-L478`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py#L471-L478) | **Bases:** `TextValueType[np.datetime64]` | **Class references:** 2 prod, 0 test

Column type for numpy points in time, stored as ISO 8601 text whose precision keeps
the time unit.

*No methods defined directly on this class (pure data/enum/marker class).*
