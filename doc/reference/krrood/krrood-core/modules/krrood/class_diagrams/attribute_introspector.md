[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-core`)](../../../README.md)

# Module `krrood.class_diagrams.attribute_introspector`

- **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/attribute_introspector.py`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/attribute_introspector.py) (84 lines)
- **Package / Subpackage:** `krrood/krrood-core`
- **Definitions:** 3 classes, 0 top-level functions, 5 total functions/methods (5 active, 0 test-only, 0 unreferenced)

## Overview

Defines the attribute discovery strategy used by `ClassDiagram`, `DataclassJSONSerializer`, `coraplex`, and `semantic_digital_twin`: `DiscoveredAttribute` (pairing a dataclass `Field` with its `public_name` and optional `PropertyDescriptor`), abstract `AttributeIntrospector`, and default `DataclassOnlyIntrospector` (filtering private/non-init fields unless overridden by `JSONMetadata`).

## Contents

- **Classes:** [`DiscoveredAttribute`](#class-discoveredattribute) (2 methods), [`AttributeIntrospector`](#class-attributeintrospector) (1 methods), [`DataclassOnlyIntrospector`](#class-dataclassonlyintrospector) (2 methods)

## Classes

### Class `DiscoveredAttribute`

**Source:** [`krrood/krrood-core/src/krrood/class_diagrams/attribute_introspector.py:L16-L41`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/attribute_introspector.py#L16-L41) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 10 prod, 0 test

Attribute discovered on a class.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `field` | `Field` | *(required)* | The dataclass field object that is wrapped. |
| `public_name` | `str \| None` | `None` | The public name of the field. |
| `property_descriptor` | `PropertyDescriptor \| None` | `None` | The property descriptor instance that manages the field. |

#### `DiscoveredAttribute.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/attribute_introspector.py:L36-L38`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/attribute_introspector.py#L36-L38) (3 LOC)

```python
def __post_init__(self)
```

**Explanation:** Dataclass post-init hook that defaults `self.public_name` to `self.field.name` whenever no explicit public alias (such as a descriptor property name) was supplied.

**Implementation Details:**
- Mutates state: `self.public_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `DiscoveredAttribute.__hash__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/attribute_introspector.py:L40-L41`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/attribute_introspector.py#L40-L41) (2 LOC)

```python
def __hash__(self) -> int
```

**Explanation:** Computes the hash of a `DiscoveredAttribute` solely from `hash(self.field)`, allowing discovered attributes to be stored in sets or used as dictionary keys keyed by their underlying dataclass `Field`.

**Returns:** `int`

**Implementation Details:**
- Key calls: `hash`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `AttributeIntrospector`

**Source:** [`krrood/krrood-core/src/krrood/class_diagrams/attribute_introspector.py:L45-L61`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/attribute_introspector.py#L45-L61) | **Bases:** `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 8 prod, 0 test

Strategy that discovers class attributes for diagramming.

Implementations return the set of dataclass-backed attributes that should appear on
a class diagram, including their public names.

#### `AttributeIntrospector.discover`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/attribute_introspector.py:L54-L61`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/attribute_introspector.py#L54-L61) (8 LOC)

```python
@abstractmethod
def discover(self, *, owner_cls: type) -> list[DiscoveredAttribute]
```

**Explanation:** Abstract strategy method that inspects `owner_cls` and returns a list of `DiscoveredAttribute` records representing the dataclass-backed fields exposed on the class diagram. Overridden by `DataclassOnlyIntrospector` and `krrood-ontomatic`'s descriptor-aware introspectors.

**Contract (Docstring):** Return discovered attributes for `owner_cls`.

The `field` of each result must be a dataclass `Field` belonging to `owner_cls`,
while `public_name` is how it should be addressed and displayed.

**Parameters:**
- `owner_cls`: `type`

**Returns:** `list[DiscoveredAttribute]`

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.class_diagrams.attribute_introspector.DataclassOnlyIntrospector.discover`, `krrood.ontomatic.property_descriptor.attribute_introspector.DescriptorAwareIntrospector.discover`
- Cross-package callers: `experiments/src/experiments/experiment_definitions.py:202 (ExperimentResult.recursive_fields)`, `experiments/src/experiments/experiment_definitions.py:227 (ExperimentResult.get_column_values)`
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:377 (WrappedClass.fields)`

### Class `DataclassOnlyIntrospector`

**Source:** [`krrood/krrood-core/src/krrood/class_diagrams/attribute_introspector.py:L65-L84`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/attribute_introspector.py#L65-L84) | **Bases:** `AttributeIntrospector` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 26 prod, 0 test

Discover only public dataclass fields (no leading underscore).

#### `DataclassOnlyIntrospector.discover`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/attribute_introspector.py:L70-L78`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/attribute_introspector.py#L70-L78) (9 LOC)

```python
def discover(self, *, owner_cls: type) -> list[DiscoveredAttribute]
```

**Explanation:** Returns a `DiscoveredAttribute` for every dataclass field on `owner_cls` (when `is_dataclass(owner_cls)` is true, otherwise `[]`) not excluded by `self.skip_field(field_=f)`. Actively invoked across `coraplex`, `semantic_digital_twin`, `krrood-serialization` (`DataclassJSONSerializer`), and `ClassDiagram` (`10` cross-package production call sites).

**Inherited Contract (`krrood.class_diagrams.attribute_introspector.AttributeIntrospector.discover`):** Return discovered attributes for `owner_cls`.

The `field` of each result must be a dataclass `Field` belonging to `owner_cls`,
while `public_name` is how it should be addressed and displayed.

**Parameters:**
- `owner_cls`: `type`

**Returns:** `list[DiscoveredAttribute]`

**Implementation Details:**
- Key calls: `is_dataclass`, `DiscoveredAttribute`, `dc_fields`, `self.skip_field`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (10 sites) (cross-pkg: 10, intra-pkg: 3, dynamic: 0, tests: 0)
- Overrides: `krrood.class_diagrams.attribute_introspector.AttributeIntrospector.discover`
- Cross-package callers: `coraplex/src/coraplex/robot_plans/actions/base.py:93 (Action.designator_parameter)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:189 (HasRobotParts._aggregate_robot_parts)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:209 (HasRobotParts.setup_robot_part_semantic_annotations)`, `semantic_digital_twin/src/semantic_digital_twin/specifications/connections.py:101 (ConnectionSpecification._create_with_dofs_kwargs)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:1136 (World.add_semantic_annotation_recursively)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:168 (WorldEntityWithID.to_json)` (+4 more)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/testing/result_verification.py:39 (placeholder_operands)`, `krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:980 (DataclassJSONSerializer.to_json)`, `krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:1007 (DataclassJSONSerializer.from_json)`

#### `DataclassOnlyIntrospector.skip_field`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/attribute_introspector.py:L80-L84`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/attribute_introspector.py#L80-L84) (5 LOC)

```python
def skip_field(self, *, field_: Field) -> bool
```

**Explanation:** Determines whether a dataclass `Field` should be omitted during discovery: if the field carries `JSONMetadata` in `field_.metadata`, honors `not json_metadata.serialize` explicitly; otherwise skips private fields starting with `_` and fields declared with `init=False`.

**Parameters:**
- `field_`: `Field`

**Returns:** `bool`

**Implementation Details:**
- Key calls: `field_.name.startswith`, `field_.metadata.get`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/attribute_introspector.py:75 (DataclassOnlyIntrospector.discover)`
