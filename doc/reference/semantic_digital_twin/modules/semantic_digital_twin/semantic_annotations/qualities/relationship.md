[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.semantic_annotations.qualities.relationship`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/relationship.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/relationship.py) (67 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (0 active, 2 test-only, 0 unreferenced)

## Overview

Defines `HasQualities`, the concept base class for semantic annotations carrying `IsQualityRelationship`-marked quality fields, enabling uniform introspection and assignment of qualities.

> **Module docstring:** The concept class of annotations that have qualities.

## Contents

- **Classes:** [`HasQualities`](#class-hasqualities) (2 methods)

## Classes

### Class `HasQualities`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/relationship.py:L27-L67`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/relationship.py#L27-L67) | **Bases:** `HasSemanticRelationships`, `Mixin` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 4 prod, 0 test

Base for annotations that have qualities (the quality relation).

Each quality mixin (such as
`semantic_digital_twin.semantic_annotations.qualities.mixins.HasRipeness`)
declares a field holding a `Quality`, marked with
`IsQualityRelationship`. `set_quality` routes a quality to the field
whose type matches it.

#### `HasQualities.set_quality`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/relationship.py:L39-L60`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/relationship.py#L39-L60) (22 LOC)

```python
@synchronized_attribute_modification
def set_quality(self, *, quality: Quality, field_name: str='') -> None
```

**Explanation:** Set `quality` as a quality of this annotation, routing it to the matching
quality field by type, and record the change in the world. A single-valued field
has its quality replaced; a list field gets it appended.

**Parameters:**
- `quality`: `Quality` — The quality to set.
- `field_name`: `str` = `''` — The name of the quality field to set the quality in, which resolves the ambiguity when several fields accept `type(quality)`. When empty, the field is chosen by type alone.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._store_in_field`, `self._choose_field_for_entity`
- Raises: `NoFieldAcceptsEntity` (If no quality field accepts `type(quality)`.); `SeveralFieldsAcceptEntity` (If several quality fields accept `type(quality)`.); `UnknownSemanticRelationshipField` (If `field_name` names no quality field of this annotation.)

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (14 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 14)
- Test references: `test/semantic_digital_twin_test/test_orm/test_fruit_persistence.py:60 (test_apple_keeps_its_ripeness_stage)`, `test/semantic_digital_twin_test/test_orm/test_fruit_persistence.py:106 (test_apple_peel_keeps_its_density_and_elasticity)`, `test/semantic_digital_twin_test/test_orm/test_fruit_persistence.py:99 (test_apple_peel_keeps_its_density_and_elasticity)`, `test/semantic_digital_twin_test/test_orm/test_fruit_persistence.py:150 (stored_and_loaded_peel_with)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_default_qualities.py:160 (test_a_perceived_quality_replaces_the_default)` (+9 more)

#### `HasQualities.qualities`

- **Kind:** `property` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/relationship.py:L63-L67`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/relationship.py#L63-L67) (5 LOC)

```python
@property
def qualities(self) -> list[Quality]
```

**Explanation:** Read-only property returning `self.related_entities(relationship_type=IsQualityRelationship)`.

**Returns:** `list[Quality]` — The qualities of this annotation, from all of its quality fields.

**Implementation Details:**
- Key calls: `self.related_entities`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (9 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 9)
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_default_qualities.py:121 (test_a_new_annotation_has_the_defaults_of_its_kind)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_default_qualities.py:148 (test_an_annotation_without_defaults_starts_without_qualities)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_default_qualities.py:188 (test_the_part_of_an_apple_has_defaults_a_generic_part_does_not)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_default_qualities.py:265 (test_the_defaults_of_a_whole_and_its_parts_survive_the_database)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_default_qualities.py:264 (test_the_defaults_of_a_whole_and_its_parts_survive_the_database)` (+4 more)
