[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.semantic_annotations.semantic_relationship`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_relationship.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_relationship.py) (151 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 2 classes, 0 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Defines the generic semantic-relationship infrastructure (`IsSemanticRelationship` and `HasSemanticRelationships`), providing field discovery (`semantic_relationship_fields`), unambiguous type/name field routing (`_choose_field_for_entity`), and storage for both part-whole and quality relationships.

> **Module docstring:** The semantic relationships of annotations to the entities held in their fields, such as
the parts of a whole or the qualities of a fruit.

Each kind of relationship marks its fields with its own subclass of
`IsSemanticRelationship`.

## Contents

- **Classes:** [`IsSemanticRelationship`](#class-issemanticrelationship) (0 methods), [`HasSemanticRelationships`](#class-hassemanticrelationships) (4 methods)

## Classes

### Class `IsSemanticRelationship`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_relationship.py:L34-L40`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_relationship.py#L34-L40) | **Bases:** `FieldMetadata` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 11 prod, 0 test

Marks a field as holding entities its owner is related to by one kind of semantic
relationship.

Each kind of relationship is a subclass.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasSemanticRelationships`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_relationship.py:L47-L151`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_relationship.py#L47-L151) | **Bases:** `SemanticAnnotation`, `Mixin` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 4 prod, 0 test

Base for annotations related to entities through fields marked with a kind of
`IsSemanticRelationship`.

An annotation can have several kinds of relationship at once, such as the parts and
the qualities of a fruit, so each method takes the kind it is about.

#### `HasSemanticRelationships.semantic_relationship_fields`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_relationship.py:L57-L66`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_relationship.py#L57-L66) (10 LOC)

```python
@classmethod
def semantic_relationship_fields(cls, *, relationship_type: type[IsSemanticRelationship]) -> list[WrappedField]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `relationship_type`: `type[IsSemanticRelationship]` — The kind of relationship.

**Returns:** `list[WrappedField]` — The fields of this class marked with `relationship_type`.

**Implementation Details:**
- Key calls: `WrappedClass(clazz=cls).fields_with_metadata`, `WrappedClass`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_relationship.py:77 (HasSemanticRelationships.related_entities)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_relationship.py:105 (HasSemanticRelationships._choose_field_for_entity)`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_default_qualities.py:61 (default_qualities_of)`

#### `HasSemanticRelationships.related_entities`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_relationship.py:L68-L85`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_relationship.py#L68-L85) (18 LOC)

```python
def related_entities(self, *, relationship_type: type[IsSemanticRelationship]) -> list[Any]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `relationship_type`: `type[IsSemanticRelationship]` — The kind of relationship.

**Returns:** `list[Any]` — The entities held in the fields of `relationship_type`, the elements of list fields one by one, leaving out fields that hold nothing.

**Implementation Details:**
- Key calls: `self.semantic_relationship_fields`, `getattr`, `entities.extend`, `entities.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/relationship.py:78 (HasParts.parts)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/relationship.py:67 (HasQualities.qualities)`

#### `HasSemanticRelationships._choose_field_for_entity`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_relationship.py:L87-L141`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_relationship.py#L87-L141) (55 LOC)

```python
def _choose_field_for_entity(self, *, entity: Any, relationship_type: type[IsSemanticRelationship], field_name: str='') -> WrappedField
```

**Explanation:** Resolves the unique dataclass field on `self` tagged with `relationship_type` whose `type_endpoint` accepts `entity` (optionally narrowed to `field_name`). Raises `UnknownSemanticRelationshipField` if `field_name` does not exist among relationship fields, `NoFieldAcceptsEntity` if no field's type matches `isinstance(entity, wrapped_field.type_endpoint)`, or `SeveralFieldsAcceptEntity` if more than one field matches.

**Parameters:**
- `entity`: `Any` — The entity to relate this annotation to.
- `relationship_type`: `type[IsSemanticRelationship]` — The kind of relationship.
- `field_name`: `str` = `''` — The name of the field to consider; when empty, every field of `relationship_type` is considered.

**Returns:** `WrappedField` — The one considered field whose type accepts `entity`.

**Implementation Details:**
- Key calls: `len`, `SeveralFieldsAcceptEntity`, `NoFieldAcceptsEntity`, `isinstance`, `UnknownSemanticRelationshipField`, `type`, `self.semantic_relationship_fields`
- Raises: `NoFieldAcceptsEntity` (If no considered field accepts `entity`.); `SeveralFieldsAcceptEntity` (If several considered fields accept it.); `UnknownSemanticRelationshipField` (If `field_name` names no field of `relationship_type`.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/relationship.py:59 (HasParts.add)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/relationship.py:55 (HasQualities.set_quality)`

#### `HasSemanticRelationships._store_in_field`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_relationship.py:L143-L151`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_relationship.py#L143-L151) (9 LOC)

```python
def _store_in_field(self, *, entity: Any, wrapped_field: WrappedField) -> None
```

**Explanation:** Put `entity` into `wrapped_field`: appended when the field holds a list,
replacing its value otherwise.

**Parameters:**
- `entity`: `Any`
- `wrapped_field`: `WrappedField`

**Returns:** `None`

**Implementation Details:**
- Key calls: `getattr(self, wrapped_field.field.name).append`, `getattr`, `setattr`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/relationship.py:70 (HasParts.add)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/relationship.py:60 (HasQualities.set_quality)`
