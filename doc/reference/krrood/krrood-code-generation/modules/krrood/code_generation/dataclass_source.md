[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-code-generation`)](../../../README.md)

# Module `krrood.code_generation.dataclass_source`

- **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/dataclass_source.py`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/dataclass_source.py) (93 lines)
- **Package / Subpackage:** `krrood/krrood-code-generation`
- **Definitions:** 3 classes, 0 top-level functions, 3 total functions/methods (3 active, 0 test-only, 0 unreferenced)

## Overview

Defines the pluggable strategy interface `ObjectSourceSerializer`, its result container `ObjectSource` (`source` string plus `referenced_types` set), and the default `DataclassConstructorSerializer`. `DataclassConstructorSerializer` delegates to `ValueSourceEmitter` to convert flat or nested dataclass instances (containing `None`, scalars, enums, or nested dataclasses) into eval-able Python constructor source.

> **Module docstring:** Conversion of dataclass instances to eval-able Python constructor source.

`ObjectSourceSerializer` is the pluggable strategy; the default,
`DataclassConstructorSerializer`, handles flat and nested dataclasses whose
fields are scalars, enum members or further dataclasses.

## Contents

- **Classes:** [`ObjectSource`](#class-objectsource) (0 methods), [`ObjectSourceSerializer`](#class-objectsourceserializer) (1 methods), [`DataclassConstructorSerializer`](#class-dataclassconstructorserializer) (2 methods)

## Classes

### Class `ObjectSource`

**Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/dataclass_source.py:L29-L42`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/dataclass_source.py#L29-L42) | **Decorators:** `@dataclass` | **Class references:** 6 prod, 0 test

The eval-able Python constructor source for an object, plus its type dependencies.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `source` | `str` | *(required)* | Eval-able Python constructor expression, e.g. `Animal(name='Rex')`. |
| `referenced_types` | `set[type]` | *(required)* | Every type referenced in `source` that must be imported for it to evaluate. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ObjectSourceSerializer`

**Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/dataclass_source.py:L49-L61`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/dataclass_source.py#L49-L61) | **Bases:** `ABC` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 0 test

Converts an object to eval-able Python constructor source.

#### `ObjectSourceSerializer.to_source`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/dataclass_source.py:L55-L61`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/dataclass_source.py#L55-L61) (7 LOC)

```python
@abstractmethod
def to_source(self, instance: Any) -> ObjectSource
```

**Explanation:** Return the constructor source and referenced types for `instance`.

**Parameters:**
- `instance`: `Any` — The object to serialize.

**Returns:** `ObjectSource` — The eval-able constructor expression and the types it needs imported.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 1)
- Overridden by: `krrood.code_generation.dataclass_source.DataclassConstructorSerializer.to_source`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/rdr/corner_case.py:83 (CornerCaseStore.to_ordered_sources)`
- Test references: `test/krrood_test/test_eql_rdr/test_corner_case.py:55 (test_to_ordered_sources_only_includes_nodes_with_a_recorded_case)`

### Class `DataclassConstructorSerializer`

**Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/dataclass_source.py:L68-L93`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/dataclass_source.py#L68-L93) | **Bases:** `ObjectSourceSerializer` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 5 test

Emits `DataclassType(field=value, ...)` source for dataclass instances whose
fields are `None`, a `supported_scalar_types` value or a nested dataclass,
and raises `ObjectNotSerializableError` for any other field value.

> **Warning:**
    Instances must be `dataclasses.asdict`-safe: no circular references, and every
    field settable through the constructor.

#### `DataclassConstructorSerializer.supported_scalar_types`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/dataclass_source.py:L80-L84`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/dataclass_source.py#L80-L84) (5 LOC)

```python
@classproperty
def supported_scalar_types(cls) -> tuple[type, ...]
```

**Explanation:** The scalar types emitted directly as field values.

**Returns:** `tuple[type, ...]` — Returns `ValueSourceEmitter.supported_scalar_types`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-code-generation/src/krrood/code_generation/dataclass_source.py:88 (DataclassConstructorSerializer.to_source)`
- Test references: `test/krrood_test/test_code_generation/test_dataclass_source.py:44 (test_to_source_raises_for_a_non_dataclass_value)`

#### `DataclassConstructorSerializer.to_source`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/dataclass_source.py:L86-L93`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/dataclass_source.py#L86-L93) (8 LOC)

```python
def to_source(self, instance: Any) -> ObjectSource
```

**Explanation (Inherited from `krrood.code_generation.dataclass_source.ObjectSourceSerializer.to_source`):** Return the constructor source and referenced types for `instance`.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `instance`: `Any` — The object to serialize.

**Returns:** `ObjectSource` — The eval-able constructor expression and the types it needs imported.

**Implementation Details:**
- Key calls: `ObjectSource`, `ast_unparse_expression`, `ValueSourceEmitter.emit_source`, `SourceEmissionContext`, `dataclasses.is_dataclass`, `isinstance`, `ObjectNotSerializableError`
- Raises: `ObjectNotSerializableError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 3)
- Overrides: `krrood.code_generation.dataclass_source.ObjectSourceSerializer.to_source`
- Polymorphic/dynamic production references: `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:1717 (render_tree)`
- Test references: `test/krrood_test/test_code_generation/test_dataclass_source.py:26 (test_to_source_emits_eval_able_constructor_source_for_a_nested_dataclass)`, `test/krrood_test/test_code_generation/test_dataclass_source.py:40 (test_to_source_raises_for_a_non_dataclass_value)`, `test/krrood_test/test_code_generation/test_dataclass_source.py:52 (test_to_source_raises_for_an_unsupported_field_type)`
