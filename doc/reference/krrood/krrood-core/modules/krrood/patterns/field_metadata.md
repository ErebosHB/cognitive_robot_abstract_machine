[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-core`)](../../../README.md)

# Module `krrood.patterns.field_metadata`

- **Source:** [`krrood/krrood-core/src/krrood/patterns/field_metadata.py`](../../../../../../../krrood/krrood-core/src/krrood/patterns/field_metadata.py) (61 lines)
- **Package / Subpackage:** `krrood/krrood-core`
- **Definitions:** 2 classes, 0 top-level functions, 3 total functions/methods (3 active, 0 test-only, 0 unreferenced)

## Overview

Defines `FieldMetadata`, the base class for type-keyed dataclass `field(metadata=...)` descriptors, alongside `JSONMetadata(serialize=True)`. Attaching metadata via `as_dict()` (`{type(self): self}`) and reading it back via `of_field()` or `of_wrapped_field()` guarantees at most one metadata instance per subclass per field; `FieldMetadata.as_dict` is one of the most heavily used cross-package APIs in CRAM (`96` cross-package production call sites across `coraplex`, `cramph`, `giskardpy`, and `semantic_digital_twin`).

## Contents

- **Classes:** [`FieldMetadata`](#class-fieldmetadata) (3 methods), [`JSONMetadata`](#class-jsonmetadata) (0 methods)

## Classes

### Class `FieldMetadata`

**Source:** [`krrood/krrood-core/src/krrood/patterns/field_metadata.py:L12-L53`](../../../../../../../krrood/krrood-core/src/krrood/patterns/field_metadata.py#L12-L53) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 9 prod, 3 test

Krrood-specific metadata carried inside a dataclass field's `metadata` mapping.

A field carries at most one instance of a given `FieldMetadata` subclass,
stored under that subclass itself as the key (attach it with `as_dict`, read
it back with `of_field`).

#### `FieldMetadata.as_dict`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/field_metadata.py:L21-L26`](../../../../../../../krrood/krrood-core/src/krrood/patterns/field_metadata.py#L21-L26) (6 LOC)

```python
def as_dict(self) -> dict[type, Self]
```

**Explanation:** Returns `{type(self): self}`, packaging the metadata instance under its own concrete subclass as the key for Python's `dataclasses.field(metadata=...)`. This convention enforces one metadata instance per subclass per field and is one of CRAM's highest-traffic cross-package APIs (`96` cross-package production call sites across `coraplex`, `cramph`, `giskardpy`, and `semantic_digital_twin`).

**Returns:** `dict[type, Self]` — a dataclass-field `metadata` mapping carrying this metadata under its own type, ready to pass to `field(metadata=...)`.

**Implementation Details:**
- Key calls: `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (96 sites) (cross-pkg: 96, intra-pkg: 5, dynamic: 0, tests: 19)
- Cross-package callers: `coraplex/src/coraplex/robot_plans/actions/base.py:65 (Action)`, `coraplex/src/coraplex/robot_plans/actions/core/placing.py:68 (PlaceAction)`, `cramph/src/cramph/composites.py:1359 (StatementNode)`, `cramph/src/cramph/node.py:969 (StatechartNode)`, `cramph/src/cramph/node.py:2610 (expanded_child_field)`, `cramph/src/cramph/plotters/plot_specs.py:97 (plot_specification_field)` (+90 more)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/graph.py:29 (Graph)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/graph.py:39 (Graph)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/relational_probabilistic_circuit.py:193 (RelationalProbabilisticCircuit)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:91 (UnivariateInputLayer)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:535 (SymbolicMathType)`
- Test references: `test/krrood_test/dataset/dataclass_field_descriptors.py:78 (HolderOfValueKeptInStorage)`, `test/krrood_test/test_class_diagram/test_fields_with_metadata.py:42 (OwnerWithMarkedAndUnmarkedFields)`, `test/krrood_test/test_class_diagram/test_fields_with_metadata.py:46 (OwnerWithMarkedAndUnmarkedFields)`, `test/krrood_test/test_class_diagram/test_fields_with_metadata.py:48 (OwnerWithMarkedAndUnmarkedFields)`, `test/krrood_test/test_class_diagram/test_fields_with_metadata.py:59 (HeirDeclaringAnotherMarkedField)` (+14 more)

#### `FieldMetadata.of_field`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/field_metadata.py:L29-L40`](../../../../../../../krrood/krrood-core/src/krrood/patterns/field_metadata.py#L29-L40) (12 LOC)

```python
@classmethod
def of_field(cls, *, clazz: type, field_name: str) -> Self | None
```

**Explanation:** Classmethod retrieving the `cls` metadata instance attached to `field_name` on dataclass `clazz`. It guards against non-dataclasses via `is_dataclass(clazz)`, finds the matching `Field` in `fields(clazz)`, and returns `field_.metadata.get(cls)` (or `None` when the class is not a dataclass, the field does not exist, or no metadata of type `cls` is present).

**Parameters:**
- `clazz`: `type`
- `field_name`: `str`

**Returns:** `Self | None` — the instance of *cls* attached to *field_name* of *clazz*, or `None` when *clazz* is not a dataclass, has no such field, or the field carries no metadata of type *cls*.

**Implementation Details:**
- Key calls: `field_.metadata.get`, `next`, `fields`, `is_dataclass`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 5, dynamic: 0, tests: 6)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/mixin.py:49 (SimulatorAdditionalProperty._attribute_name)`
- Intra-package callers: `krrood/krrood-core/src/krrood/patterns/field_metadata.py:51 (FieldMetadata.of_wrapped_field)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/attribute_predicates.py:124 (resolve_boolean_predicate)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py:196 (RoleFragment._display_name)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/terms/rules.py:274 (LiteralRule._identifying_attribute_fields)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py:256 (operand_head_noun)`
- Test references: `test/krrood_test/test_patterns/test_dataclass_field_descriptor.py:38 (test_field_keeps_its_metadata)`, `test/semantic_digital_twin_test/test_orm/test_orm.py:232 (_is_part_whole_relationship)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_screwing_annotations.py:100 (test_bolt_models_head_and_shaft_as_part_whole_relationships)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_screwing_annotations.py:101 (test_bolt_models_head_and_shaft_as_part_whole_relationships)`, `test/semantic_digital_twin_test/test_specifications.py:2530 (test_only_aperture_fields_remove_geometry_from_the_whole)` (+1 more)

#### `FieldMetadata.of_wrapped_field`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/field_metadata.py:L43-L53`](../../../../../../../krrood/krrood-core/src/krrood/patterns/field_metadata.py#L43-L53) (11 LOC)

```python
@classmethod
def of_wrapped_field(cls, *, wrapped_field: WrappedField) -> Self | None
```

**Explanation:** Convenience classmethod that looks up `cls` metadata on the underlying dataclass field represented by a `WrappedField`, delegating to `cls.of_field(clazz=wrapped_field.clazz.clazz, field_name=wrapped_field.field.name)`. Uses the raw dataclass field name rather than the wrapped public attribute alias so descriptor-backed or renamed fields still resolve their metadata accurately.

**Contract (Docstring):** > **Note:** The lookup goes through the dataclass field name, which may differ from
    the public name under which the field is addressed.

**Parameters:**
- `wrapped_field`: `WrappedField`

**Returns:** `Self | None` — the instance of *cls* attached to the dataclass field behind *wrapped_field*, or `None` when that field carries no metadata of type *cls*.

**Implementation Details:**
- Key calls: `cls.of_field`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 1, tests: 4)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/relationship.py:66 (HasParts.add)`
- Test references: `test/krrood_test/test_class_diagram/test_fields_with_metadata.py:148 (test_metadata_of_wrapped_field_carries_the_payload)`, `test/krrood_test/test_class_diagram/test_fields_with_metadata.py:151 (test_metadata_of_wrapped_field_carries_the_payload)`, `test/krrood_test/test_class_diagram/test_fields_with_metadata.py:162 (test_metadata_of_unmarked_wrapped_field_is_none)`, `test/krrood_test/test_class_diagram/test_fields_with_metadata.py:174 (test_metadata_is_found_when_the_public_name_differs_from_the_field_name)`

### Class `JSONMetadata`

**Source:** [`krrood/krrood-core/src/krrood/patterns/field_metadata.py:L57-L61`](../../../../../../../krrood/krrood-core/src/krrood/patterns/field_metadata.py#L57-L61) | **Bases:** `FieldMetadata` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 24 prod, 10 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `serialize` | `bool` | `True` | Whether the field should be serialized to JSON. |

*No methods defined directly on this class (pure data/enum/marker class).*
