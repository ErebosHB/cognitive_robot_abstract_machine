[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-ormatic`)](../../../README.md)

# Module `krrood.ormatic.field_storage`

- **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py) (585 lines)
- **Package / Subpackage:** `krrood/krrood-ormatic`
- **Definitions:** 17 classes, 0 top-level functions, 38 total functions/methods (37 active, 0 test-only, 1 unreferenced)

## Overview

Decides how `ORMatic` persists each dataclass field and each key/value inside collections using mutually exclusive `SpecificityRule` families (`FieldStorageRule` -> `FieldStorage` and `ValueStorageRule` -> `ValueStorage`). Evaluates `FieldToStore` and `ValueToStore` predicates against mapped classes, SQLAlchemy builtins, `TypeDict` custom column mappings, and KRROOD JSON serializers (`DataclassJSONSerializer` / `JSONSerializableTypeRegistry`), classifying fields into `NOT_STORED`, `TYPE`, `BUILTIN`, `MANY_TO_ONE`, `MANY_TO_MANY`, `CUSTOM_TYPE`, or `JSON` while rejecting ambiguous rule overlap via `AmbiguousRuleError`.

> **Module docstring:** Decides how ORMatic stores each field of a mapped class.

Every way of storing a field is a `FieldStorage` member, and one
`FieldStorageRule` per member states the complete condition under which it
applies. The rules form a `krrood.patterns.specificity_ranking.SpecificityRule`
family: their conditions exclude each other, so no rule relies on the order in which the
rules are checked, and a field claimed by two rules raises
`krrood.patterns.exceptions.AmbiguousRuleError`.

## Contents

- **Classes:** [`FieldStorage`](#class-fieldstorage) (0 methods), [`FieldToStore`](#class-fieldtostore) (11 methods), [`ValueStorage`](#class-valuestorage) (0 methods), [`ValueToStore`](#class-valuetostore) (2 methods), [`ValueStorageRule`](#class-valuestoragerule) (2 methods), [`ReferenceRule`](#class-referencerule) (2 methods), [`ColumnRule`](#class-columnrule) (2 methods), [`JSONValueRule`](#class-jsonvaluerule) (2 methods), [`FieldStorageRule`](#class-fieldstoragerule) (2 methods), [`NotStoredRule`](#class-notstoredrule) (2 methods), [`TypeRule`](#class-typerule) (2 methods), [`BuiltinRule`](#class-builtinrule) (2 methods), [`ManyToOneRule`](#class-manytoonerule) (2 methods), [`ManyToManyRule`](#class-manytomanyrule) (2 methods), [`CustomTypeRule`](#class-customtyperule) (2 methods), [`JSONRule`](#class-jsonrule) (2 methods), [`FieldClassifier`](#class-fieldclassifier) (1 methods)

## Classes

### Class `FieldStorage`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:L39-L78`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py#L39-L78) | **Bases:** `enum.Enum` | **Class references:** 18 prod, 22 test

The ways ORMatic can store a field.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `FieldToStore`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:L85-L214`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py#L85-L214) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 23 prod, 3 test

A field of a mapped class, together with the ORMatic instance whose mapped classes and
type mappings decide how it is stored.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `wrapped_field` | `WrappedField` | *(required)* | The field to decide on. |
| `ormatic` | `ORMatic` | `field(repr=False)` | The ORMatic instance that stores the field. |
| `sqlalchemy_builtins` | `ClassVar[tuple[type, ...]]` | `(int, float, str, bool, bytes, NoneType)` | The builtins SQLAlchemy maps to a column type by itself. |

#### `FieldToStore.__repr__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:L113-L116`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py#L113-L116) (4 LOC)

```python
def __repr__(self) -> str
```

**Explanation:** Returns `'ClassName.field_name'` from `self.wrapped_field` so diagnostic messages and `AmbiguousRuleError` exceptions clearly identify which domain class and field caused a storage-rule conflict.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `FieldToStore.type_endpoint`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:L119-L123`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py#L119-L123) (5 LOC)

```python
@property
def type_endpoint(self) -> type
```

**Explanation:** Read-only property returning `self.wrapped_field.type_endpoint`.

**Returns:** `type` — The type the field ultimately points to.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (7 sites) (cross-pkg: 0, intra-pkg: 7, dynamic: 7, tests: 4)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:130 (FieldToStore.holds_a_sqlalchemy_builtin)`, `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:194 (FieldToStore.cannot_be_stored)`, `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:400 (NotStoredRule.describe)`, `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:456 (ManyToOneRule.applies)`, `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:509 (CustomTypeRule.applies)`, `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:520 (CustomTypeRule.describe)` (+1 more)
- Test references: `test/krrood_test/test_class_diagram/test_class_diagram.py:97 (test_create_nodes_for_specialized_generic)`, `test/krrood_test/test_class_diagram/test_class_diagram.py:102 (test_create_nodes_for_specialized_generic)`, `test/krrood_test/test_patterns/test_subclass_safe_generic.py:86 (test_multi_generic_through_inheritance)`, `test/krrood_test/test_patterns/test_subclass_safe_generic.py:84 (test_multi_generic_through_inheritance)`

#### `FieldToStore.holds_a_sqlalchemy_builtin`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:L126-L130`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py#L126-L130) (5 LOC)

```python
@property
def holds_a_sqlalchemy_builtin(self) -> bool
```

**Explanation:** Read-only property returning `self.type_endpoint in self.sqlalchemy_builtins`.

**Returns:** `bool` — True if the field's type is a builtin SQLAlchemy maps by itself.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:436 (BuiltinRule.applies)`, `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:513 (CustomTypeRule.applies)`, `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:548 (JSONRule.applies)`

#### `FieldToStore.is_mapped`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:L132-L136`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py#L132-L136) (5 LOC)

```python
def is_mapped(self, *, clazz: type) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `clazz`: `type`

**Returns:** `bool` — True if a table maps the class.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:161 (FieldToStore.is_stored_as_a_value)`, `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:200 (FieldToStore.cannot_be_stored)`, `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:267 (ValueToStore.is_mapped)`, `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:456 (ManyToOneRule.applies)`, `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:514 (CustomTypeRule.applies)`, `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:536 (JSONRule.applies)`

#### `FieldToStore.has_type_mapping`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:L138-L142`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py#L138-L142) (5 LOC)

```python
def has_type_mapping(self, *, clazz: type) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `clazz`: `type`

**Returns:** `bool` — True if the type mappings give a column type for the class.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:162 (FieldToStore.is_stored_as_a_value)`, `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:278 (ValueToStore.has_column_type)`, `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:515 (CustomTypeRule.applies)`, `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:549 (JSONRule.applies)`

#### `FieldToStore.has_json_serializer`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:L144-L151`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py#L144-L151) (8 LOC)

```python
def has_json_serializer(self, *, clazz: type) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `clazz`: `type`

**Returns:** `bool` — True if a JSON serializer is registered for the class hierarchy, or the class is a dataclass, which `DataclassJSONSerializer` writes.

**Implementation Details:**
- Key calls: `JSONSerializableTypeRegistry().has_type_specific_serializer`, `JSONSerializableTypeRegistry`, `DataclassJSONSerializer.matches_generic_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:162 (FieldToStore.is_stored_as_a_value)`, `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:352 (JSONValueRule.applies)`, `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:550 (JSONRule.applies)`

#### `FieldToStore.is_stored_as_a_value`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:L153-L163`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py#L153-L163) (11 LOC)

```python
def is_stored_as_a_value(self, *, clazz: type) -> bool
```

**Explanation:** Whether values of the class are stored whole in their owner's row, so a free type
parameter of the class leaves nothing undecided about how to store them.

**Parameters:**
- `clazz`: `type`

**Returns:** `bool` — True if no table maps the class and a type mapping or a JSON serializer stores it.

**Implementation Details:**
- Key calls: `self.is_mapped`, `self.has_type_mapping`, `self.has_json_serializer`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:201 (FieldToStore.cannot_be_stored)`

#### `FieldToStore.collection_shape`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:L166-L172`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py#L166-L172) (7 LOC)

```python
@property
def collection_shape(self) -> CollectionShape | None
```

**Explanation:** Read-only property returning `CollectionShape.from_annotation(annotation=self.wrapped_field.resolved_type)`.

**Returns:** `CollectionShape | None` — The shape of the collection the field holds, or None if it holds none.

**Implementation Details:**
- Key calls: `CollectionShape.from_annotation`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:474 (ManyToManyRule.applies)`, `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:540 (JSONRule.applies)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:1145 (WrappedTable.create_many_to_many_relationship)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:1322 (WrappedTable.create_json_column)`

#### `FieldToStore.value_storage`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:L174-L185`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py#L174-L185) (12 LOC)

```python
def value_storage(self, *, value_type: type) -> ValueStorage
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `value_type`: `type` — The type of a key or value of the collection the field holds.

**Returns:** `ValueStorage` — How keys or values of the type are stored, as the `ValueStorageRule` family decides.

**Implementation Details:**
- Key calls: `ValueStorageRule.most_applicable`, `ValueToStore`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:482 (ManyToManyRule.applies)`, `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:485 (ManyToManyRule.applies)`, `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:543 (JSONRule.applies)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:1156 (WrappedTable.create_many_to_many_relationship)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:1177 (WrappedTable.create_many_to_many_relationship)`
- Test references: `test/krrood_test/test_ormatic/test_field_storage.py:101 (test_key_or_value_of_a_collection_is_stored_the_way_its_type_calls_for)`

#### `FieldToStore.cannot_be_stored`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:L188-L206`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py#L188-L206) (19 LOC)

```python
@property
def cannot_be_stored(self) -> bool
```

**Explanation:** Whether the field's type leaves ORMatic no way to store it: a dictionary without
key and value types, or a generic class with free type parameters that nothing
in the class diagram could fill.

**Returns:** `bool`

**Implementation Details:**
- Key calls: `isclass`, `self.is_mapped`, `self.is_stored_as_a_value`, `any`, `issubclass`, `alternative_mapping.original_class`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:214 (FieldToStore.holds_a_storable_value)`, `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:396 (NotStoredRule.applies)`, `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:416 (TypeRule.applies)`

#### `FieldToStore.holds_a_storable_value`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:L209-L214`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py#L209-L214) (6 LOC)

```python
@property
def holds_a_storable_value(self) -> bool
```

**Explanation:** Read-only property returning `not self.wrapped_field.is_type_type and (not self.cannot_be_stored)`.

**Returns:** `bool` — True if the field holds values rather than classes, and ORMatic can store them.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:434 (BuiltinRule.applies)`, `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:454 (ManyToOneRule.applies)`, `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:476 (ManyToManyRule.applies)`, `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:511 (CustomTypeRule.applies)`, `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:536 (JSONRule.applies)`

### Class `ValueStorage`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:L220-L243`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py#L220-L243) | **Bases:** `enum.Enum` | **Class references:** 20 prod, 9 test

The ways ORMatic can store a key or a value of a collection.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ValueToStore`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:L247-L279`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py#L247-L279) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 0 test

The type of a key or value of a collection a field holds.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `value_type` | `type` | *(required)* | The type. |
| `field_to_store` | `FieldToStore` | *(required)* | The field holding the collection. |

#### `ValueToStore.is_mapped`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:L263-L267`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py#L263-L267) (5 LOC)

```python
@property
def is_mapped(self) -> bool
```

**Explanation:** Read-only property returning `self.field_to_store.is_mapped(clazz=self.value_type)`.

**Returns:** `bool` — True if a table maps the type.

**Implementation Details:**
- Key calls: `self.field_to_store.is_mapped`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:315 (ReferenceRule.applies)`, `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:329 (ColumnRule.applies)`, `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:346 (JSONValueRule.applies)`

#### `ValueToStore.has_column_type`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:L270-L279`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py#L270-L279) (10 LOC)

```python
@property
def has_column_type(self) -> bool
```

**Explanation:** Read-only property returning `self.value_type in FieldToStore.sqlalchemy_builtins or (isclass(self.value_type) and issubclass(self.value_type, enum.Enum)) or self.field_to_store.has_type_mapping(clazz=self.valu`.

**Returns:** `bool` — True if a column type exists for the type: a builtin SQLAlchemy maps by itself, an enum, or a type with a type mapping.

**Implementation Details:**
- Key calls: `isclass`, `issubclass`, `self.field_to_store.has_type_mapping`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:329 (ColumnRule.applies)`, `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:347 (JSONValueRule.applies)`

### Class `ValueStorageRule`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:L282-L301`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py#L282-L301) | **Bases:** `SpecificityRule`, `ABC` | **Class references:** 4 prod, 0 test

The condition under which a key or value of a collection is stored in one
particular way.

#### `ValueStorageRule.storage`

- **Kind:** `abstractmethod` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:L290-L293`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py#L290-L293) (4 LOC)

```python
@classproperty
@abstractmethod
def storage(cls) -> ValueStorage
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `ValueStorage` — The way of storing a value that this rule decides on.

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overridden by: `krrood.ormatic.field_storage.ReferenceRule.storage`, `krrood.ormatic.field_storage.ColumnRule.storage`, `krrood.ormatic.field_storage.JSONValueRule.storage`

#### `ValueStorageRule.applies`

- **Kind:** `abstract_classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:L297-L301`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py#L297-L301) (5 LOC)

```python
@classmethod
@abstractmethod
def applies(cls, *, value_to_store: ValueToStore) -> bool
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `value_to_store`: `ValueToStore` — The type of the key or value to decide on.

**Returns:** `bool` — True if the value is stored the way this rule stands for.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.patterns.specificity_ranking.SpecificityRule.applies) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.patterns.specificity_ranking.SpecificityRule.applies`
- Overridden by: `krrood.ormatic.field_storage.ReferenceRule.applies`, `krrood.ormatic.field_storage.ColumnRule.applies`, `krrood.ormatic.field_storage.JSONValueRule.applies`

### Class `ReferenceRule`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:L304-L315`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py#L304-L315) | **Bases:** `ValueStorageRule` | **Class references:** 0 prod, 0 test

Instances of a mapped class.

#### `ReferenceRule.storage`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:L310-L311`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py#L310-L311) (2 LOC)

```python
@classproperty
def storage(cls) -> ValueStorage
```

**Explanation:** Class-level property returning `ValueStorage.REFERENCE`.

**Returns:** `ValueStorage` — The way of storing a value that this rule decides on.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `krrood.ormatic.field_storage.ValueStorageRule.storage`
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:185 (FieldToStore.value_storage)`, `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:585 (FieldClassifier.classify)`

#### `ReferenceRule.applies`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:L314-L315`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py#L314-L315) (2 LOC)

```python
@classmethod
def applies(cls, *, value_to_store: ValueToStore) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `value_to_store`: `ValueToStore` — The type of the key or value to decide on.

**Returns:** `bool` — True if the value is stored the way this rule stands for.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.patterns.specificity_ranking.SpecificityRule.applies) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ormatic.field_storage.ValueStorageRule.applies`, `krrood.patterns.specificity_ranking.SpecificityRule.applies`

### Class `ColumnRule`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:L318-L329`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py#L318-L329) | **Bases:** `ValueStorageRule` | **Class references:** 0 prod, 0 test

Values of a type no table maps, but a column type exists for.

#### `ColumnRule.storage`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:L324-L325`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py#L324-L325) (2 LOC)

```python
@classproperty
def storage(cls) -> ValueStorage
```

**Explanation:** Class-level property returning `ValueStorage.COLUMN`.

**Returns:** `ValueStorage` — The way of storing a value that this rule decides on.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `krrood.ormatic.field_storage.ValueStorageRule.storage`
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:185 (FieldToStore.value_storage)`, `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:585 (FieldClassifier.classify)`

#### `ColumnRule.applies`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:L328-L329`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py#L328-L329) (2 LOC)

```python
@classmethod
def applies(cls, *, value_to_store: ValueToStore) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `value_to_store`: `ValueToStore` — The type of the key or value to decide on.

**Returns:** `bool` — True if the value is stored the way this rule stands for.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.patterns.specificity_ranking.SpecificityRule.applies) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ormatic.field_storage.ValueStorageRule.applies`, `krrood.patterns.specificity_ranking.SpecificityRule.applies`

### Class `JSONValueRule`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:L332-L354`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py#L332-L354) | **Bases:** `ValueStorageRule` | **Class references:** 0 prod, 0 test

Values of a type that krrood's JSON serializer writes and no column type exists
for: other builtins, classes, and types with a JSON serializer.

#### `JSONValueRule.storage`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:L339-L340`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py#L339-L340) (2 LOC)

```python
@classproperty
def storage(cls) -> ValueStorage
```

**Explanation:** Class-level property returning `ValueStorage.JSON`.

**Returns:** `ValueStorage` — The way of storing a value that this rule decides on.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `krrood.ormatic.field_storage.ValueStorageRule.storage`
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:185 (FieldToStore.value_storage)`, `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:585 (FieldClassifier.classify)`

#### `JSONValueRule.applies`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:L343-L354`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py#L343-L354) (12 LOC)

```python
@classmethod
def applies(cls, *, value_to_store: ValueToStore) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `value_to_store`: `ValueToStore` — The type of the key or value to decide on.

**Returns:** `bool` — True if the value is stored the way this rule stands for.

**Implementation Details:**
- Key calls: `behaves_like_a_built_in_type`, `get_origin`, `value_to_store.field_to_store.has_json_serializer`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.patterns.specificity_ranking.SpecificityRule.applies) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ormatic.field_storage.ValueStorageRule.applies`, `krrood.patterns.specificity_ranking.SpecificityRule.applies`

### Class `FieldStorageRule`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:L360-L384`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py#L360-L384) | **Bases:** `SpecificityRule`, `ABC` | **Class references:** 8 prod, 0 test

The condition under which a field is stored in one particular way.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `storage` | `ClassVar[FieldStorage]` | *(required)* | The way of storing a field that this rule decides on. |

#### `FieldStorageRule.applies`

- **Kind:** `abstract_classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:L372-L376`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py#L372-L376) (5 LOC)

```python
@classmethod
@abstractmethod
def applies(cls, *, field_to_store: FieldToStore) -> bool
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `field_to_store`: `FieldToStore` — The field to decide on.

**Returns:** `bool` — True if the field is stored the way this rule stands for.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.patterns.specificity_ranking.SpecificityRule.applies) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.patterns.specificity_ranking.SpecificityRule.applies`
- Overridden by: `krrood.ormatic.field_storage.NotStoredRule.applies`, `krrood.ormatic.field_storage.TypeRule.applies`, `krrood.ormatic.field_storage.BuiltinRule.applies`, `krrood.ormatic.field_storage.ManyToOneRule.applies`, `krrood.ormatic.field_storage.ManyToManyRule.applies`, `krrood.ormatic.field_storage.CustomTypeRule.applies`, `krrood.ormatic.field_storage.JSONRule.applies`

#### `FieldStorageRule.describe`

- **Kind:** `abstract_classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:L380-L384`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py#L380-L384) (5 LOC)

```python
@classmethod
@abstractmethod
def describe(cls, *, field_to_store: FieldToStore) -> str
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `field_to_store`: `FieldToStore` — A field this rule applies to.

**Returns:** `str` — A sentence for the log saying how the field is stored.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `krrood.ormatic.field_storage.NotStoredRule.describe`, `krrood.ormatic.field_storage.TypeRule.describe`, `krrood.ormatic.field_storage.BuiltinRule.describe`, `krrood.ormatic.field_storage.ManyToOneRule.describe`, `krrood.ormatic.field_storage.ManyToManyRule.describe`, `krrood.ormatic.field_storage.CustomTypeRule.describe`, `krrood.ormatic.field_storage.JSONRule.describe`
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:584 (FieldClassifier.classify)`

### Class `NotStoredRule`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:L387-L402`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py#L387-L402) | **Bases:** `FieldStorageRule` | **Class references:** 0 prod, 0 test

Fields whose type ORMatic has no way to store.

#### `NotStoredRule.applies`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:L395-L396`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py#L395-L396) (2 LOC)

```python
@classmethod
def applies(cls, *, field_to_store: FieldToStore) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `field_to_store`: `FieldToStore` — The field to decide on.

**Returns:** `bool` — True if the field is stored the way this rule stands for.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.patterns.specificity_ranking.SpecificityRule.applies) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ormatic.field_storage.FieldStorageRule.applies`, `krrood.patterns.specificity_ranking.SpecificityRule.applies`

#### `NotStoredRule.describe`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:L399-L402`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py#L399-L402) (4 LOC)

```python
@classmethod
def describe(cls, *, field_to_store: FieldToStore) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `field_to_store`: `FieldToStore` — A field this rule applies to.

**Returns:** `str` — A sentence for the log saying how the field is stored.

**Implementation Details:**
- Key calls: `issubclass`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.ormatic.field_storage.FieldStorageRule.describe`
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:584 (FieldClassifier.classify)`

### Class `TypeRule`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:L405-L421`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py#L405-L421) | **Bases:** `FieldStorageRule` | **Class references:** 0 prod, 0 test

Fields that hold classes.

#### `TypeRule.applies`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:L413-L417`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py#L413-L417) (5 LOC)

```python
@classmethod
def applies(cls, *, field_to_store: FieldToStore) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `field_to_store`: `FieldToStore` — The field to decide on.

**Returns:** `bool` — True if the field is stored the way this rule stands for.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.patterns.specificity_ranking.SpecificityRule.applies) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ormatic.field_storage.FieldStorageRule.applies`, `krrood.patterns.specificity_ranking.SpecificityRule.applies`

#### `TypeRule.describe`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:L420-L421`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py#L420-L421) (2 LOC)

```python
@classmethod
def describe(cls, *, field_to_store: FieldToStore) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `field_to_store`: `FieldToStore` — A field this rule applies to.

**Returns:** `str` — A sentence for the log saying how the field is stored.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.ormatic.field_storage.FieldStorageRule.describe`
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:584 (FieldClassifier.classify)`

### Class `BuiltinRule`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:L424-L441`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py#L424-L441) | **Bases:** `FieldStorageRule` | **Class references:** 0 prod, 0 test

Single values of a builtin that SQLAlchemy maps by itself.

#### `BuiltinRule.applies`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:L432-L437`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py#L432-L437) (6 LOC)

```python
@classmethod
def applies(cls, *, field_to_store: FieldToStore) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `field_to_store`: `FieldToStore` — The field to decide on.

**Returns:** `bool` — True if the field is stored the way this rule stands for.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.patterns.specificity_ranking.SpecificityRule.applies) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ormatic.field_storage.FieldStorageRule.applies`, `krrood.patterns.specificity_ranking.SpecificityRule.applies`

#### `BuiltinRule.describe`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:L440-L441`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py#L440-L441) (2 LOC)

```python
@classmethod
def describe(cls, *, field_to_store: FieldToStore) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `field_to_store`: `FieldToStore` — A field this rule applies to.

**Returns:** `str` — A sentence for the log saying how the field is stored.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.ormatic.field_storage.FieldStorageRule.describe`
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:584 (FieldClassifier.classify)`

### Class `ManyToOneRule`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:L444-L461`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py#L444-L461) | **Bases:** `FieldStorageRule` | **Class references:** 0 prod, 0 test

Single references to an instance of a mapped class.

#### `ManyToOneRule.applies`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:L452-L457`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py#L452-L457) (6 LOC)

```python
@classmethod
def applies(cls, *, field_to_store: FieldToStore) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `field_to_store`: `FieldToStore` — The field to decide on.

**Returns:** `bool` — True if the field is stored the way this rule stands for.

**Implementation Details:**
- Key calls: `field_to_store.is_mapped`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.patterns.specificity_ranking.SpecificityRule.applies) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ormatic.field_storage.FieldStorageRule.applies`, `krrood.patterns.specificity_ranking.SpecificityRule.applies`

#### `ManyToOneRule.describe`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:L460-L461`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py#L460-L461) (2 LOC)

```python
@classmethod
def describe(cls, *, field_to_store: FieldToStore) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `field_to_store`: `FieldToStore` — A field this rule applies to.

**Returns:** `str` — A sentence for the log saying how the field is stored.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.ormatic.field_storage.FieldStorageRule.describe`
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:584 (FieldClassifier.classify)`

### Class `ManyToManyRule`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:L464-L497`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py#L464-L497) | **Bases:** `FieldStorageRule` | **Class references:** 0 prod, 0 test

Collections, nested ones and dictionaries included, that hold instances of a mapped
class as their values or keys.

#### `ManyToManyRule.applies`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:L473-L493`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py#L473-L493) (21 LOC)

```python
@classmethod
def applies(cls, *, field_to_store: FieldToStore) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `field_to_store`: `FieldToStore` — The field to decide on.

**Returns:** `bool` — True if the field is stored the way this rule stands for.

**Implementation Details:**
- Key calls: `all`, `field_to_store.value_storage`, `len`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.patterns.specificity_ranking.SpecificityRule.applies) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ormatic.field_storage.FieldStorageRule.applies`, `krrood.patterns.specificity_ranking.SpecificityRule.applies`

#### `ManyToManyRule.describe`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:L496-L497`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py#L496-L497) (2 LOC)

```python
@classmethod
def describe(cls, *, field_to_store: FieldToStore) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `field_to_store`: `FieldToStore` — A field this rule applies to.

**Returns:** `str` — A sentence for the log saying how the field is stored.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.ormatic.field_storage.FieldStorageRule.describe`
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:584 (FieldClassifier.classify)`

### Class `CustomTypeRule`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:L500-L521`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py#L500-L521) | **Bases:** `FieldStorageRule` | **Class references:** 0 prod, 2 test

Single values of a type that the type mappings give a column type for.

#### `CustomTypeRule.applies`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:L508-L516`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py#L508-L516) (9 LOC)

```python
@classmethod
def applies(cls, *, field_to_store: FieldToStore) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `field_to_store`: `FieldToStore` — The field to decide on.

**Returns:** `bool` — True if the field is stored the way this rule stands for.

**Implementation Details:**
- Key calls: `field_to_store.is_mapped`, `field_to_store.has_type_mapping`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.patterns.specificity_ranking.SpecificityRule.applies) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ormatic.field_storage.FieldStorageRule.applies`, `krrood.patterns.specificity_ranking.SpecificityRule.applies`

#### `CustomTypeRule.describe`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:L519-L521`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py#L519-L521) (3 LOC)

```python
@classmethod
def describe(cls, *, field_to_store: FieldToStore) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `field_to_store`: `FieldToStore` — A field this rule applies to.

**Returns:** `str` — A sentence for the log saying how the field is stored.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Overrides: `krrood.ormatic.field_storage.FieldStorageRule.describe`
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:584 (FieldClassifier.classify)`
- Test references: `test/krrood_test/test_ormatic/test_field_storage.py:111 (test_classification_logs_how_the_field_is_stored)`

### Class `JSONRule`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:L524-L555`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py#L524-L555) | **Bases:** `FieldStorageRule` | **Class references:** 0 prod, 0 test

Values that krrood's JSON serializer writes: collections, nested ones and
dictionaries included, whose keys and values hold no mapped class, and values of a
type with a JSON serializer of its own.

#### `JSONRule.applies`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:L534-L551`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py#L534-L551) (18 LOC)

```python
@classmethod
def applies(cls, *, field_to_store: FieldToStore) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `field_to_store`: `FieldToStore` — The field to decide on.

**Returns:** `bool` — True if the field is stored the way this rule stands for.

**Implementation Details:**
- Key calls: `field_to_store.has_type_mapping`, `field_to_store.has_json_serializer`, `all`, `field_to_store.value_storage`, `field_to_store.is_mapped`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.patterns.specificity_ranking.SpecificityRule.applies) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ormatic.field_storage.FieldStorageRule.applies`, `krrood.patterns.specificity_ranking.SpecificityRule.applies`

#### `JSONRule.describe`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:L554-L555`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py#L554-L555) (2 LOC)

```python
@classmethod
def describe(cls, *, field_to_store: FieldToStore) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `field_to_store`: `FieldToStore` — A field this rule applies to.

**Returns:** `str` — A sentence for the log saying how the field is stored.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.ormatic.field_storage.FieldStorageRule.describe`
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:584 (FieldClassifier.classify)`

### Class `FieldClassifier`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:L562-L585`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py#L562-L585) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

Decides how each field is stored by asking the `FieldStorageRule` family.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `ormatic` | `ORMatic` | *(required)* | The ORMatic instance whose mapped classes and type mappings the rules consult. |

#### `FieldClassifier.classify`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:L572-L585`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py#L572-L585) (14 LOC)

```python
def classify(self, *, wrapped_field: WrappedField) -> FieldStorage
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `wrapped_field`: `WrappedField` — The field to decide on.

**Returns:** `FieldStorage` — How the field is stored, or `FieldStorage.NOT_STORED` if no rule applies.

**Implementation Details:**
- Key calls: `logger.info`, `rule.describe`, `FieldStorageRule.most_applicable`, `FieldToStore`
- Raises: `AmbiguousRuleError` (If more than one rule applies.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:993 (WrappedTable.parse_field)`
