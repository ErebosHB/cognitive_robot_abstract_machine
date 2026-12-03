[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-ormatic`)](../../../../README.md)

# Module `krrood.ormatic.data_access_objects.symbol_graph_mappings`

- **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/symbol_graph_mappings.py`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/symbol_graph_mappings.py) (72 lines)
- **Package / Subpackage:** `krrood/krrood-ormatic`
- **Definitions:** 2 classes, 0 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Provides built-in `AlternativeMapping` implementations `SymbolGraphMapping` and `WrappedInstanceMapping` for persisting a `krrood.symbol_graph.symbol_graph.SymbolGraph` and its wrapped `Symbol` instances and `PredicateClassRelation` edges through ORMatic.

> **Module docstring:** The alternative mappings that persist a
`krrood.symbol_graph.symbol_graph.SymbolGraph` and the instances it wraps.

## Contents

- **Classes:** [`SymbolGraphMapping`](#class-symbolgraphmapping) (2 methods), [`WrappedInstanceMapping`](#class-wrappedinstancemapping) (2 methods)

## Classes

### Class `SymbolGraphMapping`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/symbol_graph_mappings.py:L22-L52`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/symbol_graph_mappings.py#L22-L52) | **Bases:** `AlternativeMapping[SymbolGraph]` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 0 prod, 2 test

Mapping specific for SymbolGraph.

Import this class when you want to persist SymbolGraph.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `instances` | `list[WrappedInstance]` | *(required)* | The instances the graph wraps. |
| `predicate_relations` | `list[PredicateClassRelation]` | *(required)* | The relations between the wrapped instances. |

#### `SymbolGraphMapping.from_domain_object`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/symbol_graph_mappings.py:L40-L44`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/symbol_graph_mappings.py#L40-L44) (5 LOC)

```python
@classmethod
def from_domain_object(cls, *, obj: SymbolGraph) -> Self
```

**Explanation (Inherited from `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.from_domain_object`):** Create this from a domain object.

Do not create any DAOs here but the target DAO of `T`. The rest of the `to_dao`
algorithm will process the fields of the created instance.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `obj`: `SymbolGraph` — The source object.

**Returns:** `Self` — A new instance of this mapping class.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.from_domain_object) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.from_domain_object`
- Test references: `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:118 (test_rotation_survives_being_stored_as_axis_angle)`, `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:151 (test_a_vector_pair_survives_being_stored)`

#### `SymbolGraphMapping.to_domain_object`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/symbol_graph_mappings.py:L46-L52`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/symbol_graph_mappings.py#L46-L52) (7 LOC)

```python
def to_domain_object(self) -> SymbolGraph
```

**Explanation (Inherited from `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.to_domain_object`):** Create a domain object from this instance.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `SymbolGraph` — The constructed domain object.

**Implementation Details:**
- Key calls: `result.add_relation`, `result.add_instance`, `SymbolGraph`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.to_domain_object) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.to_domain_object`
- Test references: `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:119 (test_rotation_survives_being_stored_as_axis_angle)`, `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:151 (test_a_vector_pair_survives_being_stored)`

### Class `WrappedInstanceMapping`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/symbol_graph_mappings.py:L56-L72`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/symbol_graph_mappings.py#L56-L72) | **Bases:** `AlternativeMapping[WrappedInstance]` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 0 prod, 2 test

Mapping specific for a `krrood.symbol_graph.symbol_graph.WrappedInstance`,
which persists only the symbol it wraps.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `instance` | `Symbol \| None` | *(required)* | The wrapped symbol. |

#### `WrappedInstanceMapping.from_domain_object`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/symbol_graph_mappings.py:L68-L69`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/symbol_graph_mappings.py#L68-L69) (2 LOC)

```python
@classmethod
def from_domain_object(cls, *, obj: WrappedInstance) -> Self
```

**Explanation (Inherited from `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.from_domain_object`):** Create this from a domain object.

Do not create any DAOs here but the target DAO of `T`. The rest of the `to_dao`
algorithm will process the fields of the created instance.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `obj`: `WrappedInstance` — The source object.

**Returns:** `Self` — A new instance of this mapping class.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.from_domain_object) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.from_domain_object`
- Test references: `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:118 (test_rotation_survives_being_stored_as_axis_angle)`, `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:151 (test_a_vector_pair_survives_being_stored)`

#### `WrappedInstanceMapping.to_domain_object`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/symbol_graph_mappings.py:L71-L72`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/symbol_graph_mappings.py#L71-L72) (2 LOC)

```python
def to_domain_object(self) -> WrappedInstance
```

**Explanation (Inherited from `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.to_domain_object`):** Create a domain object from this instance.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `WrappedInstance` — The constructed domain object.

**Implementation Details:**
- Key calls: `WrappedInstance`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.to_domain_object) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.ormatic.data_access_objects.alternative_mappings.AlternativeMapping.to_domain_object`
- Test references: `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:119 (test_rotation_survives_being_stored_as_axis_angle)`, `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:151 (test_a_vector_pair_survives_being_stored)`
