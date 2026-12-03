[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.part_finding.relationships`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/relationships.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/relationships.py) (159 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 1 classes, 0 top-level functions, 10 total functions/methods (10 active, 0 test-only, 0 unreferenced)

## Overview

Implements `PartRelationshipInspector` to introspect part-whole relationship fields declared on `HasParts` semantic annotation subclasses, resolving relationship metadata by field name or part type and checking whether single/multi-part slots are already populated.

> **Module docstring:** The part-whole relationships of annotation types whose parts can be split off the shape
of the annotation's root body.

## Contents

- **Classes:** [`PartRelationshipInspector`](#class-partrelationshipinspector) (10 methods)

## Classes

### Class `PartRelationshipInspector`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/relationships.py:L27-L159`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/relationships.py#L27-L159) | **Decorators:** `@dataclass` | **Class references:** 11 prod, 4 test

Tells what a part-whole relationship field of an annotation type asks for: which
type of part, how many, and whether they are optional.

Only covers relationships whose parts have a body of their own, so that they can be
split off the mesh of the annotation's root body.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `relationship_field` | `WrappedField` | *(required)* | The field of the annotation type that holds the parts. |

#### `PartRelationshipInspector.all_of_type`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/relationships.py:L42-L56`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/relationships.py#L42-L56) (15 LOC)

```python
@classmethod
def all_of_type(cls, *, whole_type: type[HasParts]) -> list[PartRelationshipInspector]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `whole_type`: `type[HasParts]` — A type of annotation.

**Returns:** `list[PartRelationshipInspector]` — Its part-whole relationships whose parts have a body of their own, in declaration order.

**Implementation Details:**
- Key calls: `cls`, `whole_type.semantic_relationship_fields`, `issubclass`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/server.py:277 (PartFindingServer.is_answerable)`, `semantic_digital_twin/src/semantic_digital_twin/part_finding/annotation_part_finder.py:70 (AnnotationPartFinder.find_parts)`, `semantic_digital_twin/src/semantic_digital_twin/part_finding/relationships.py:67 (PartRelationshipInspector.named)`, `semantic_digital_twin/src/semantic_digital_twin/part_finding/relationships.py:99 (PartRelationshipInspector.from_part_type)`
- Test references: `test/semantic_digital_twin_test/test_part_finding/test_locating.py:144 (test_a_mug_calls_for_one_optional_handle_and_one_optional_rim)`, `test/semantic_digital_twin_test/test_part_finding/test_locating.py:160 (test_a_dining_table_calls_for_any_number_of_legs)`

#### `PartRelationshipInspector.named`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/relationships.py:L59-L76`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/relationships.py#L59-L76) (18 LOC)

```python
@classmethod
def named(cls, *, whole_type: type[HasParts], name: str) -> PartRelationshipInspector
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `whole_type`: `type[HasParts]` — A type of annotation.
- `name`: `str` — The name of one of its part-whole relationship fields.

**Returns:** `PartRelationshipInspector` — That relationship.

**Implementation Details:**
- Key calls: `UnknownSemanticRelationshipField`, `cls.all_of_type`
- Raises: `UnknownSemanticRelationshipField`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/part_finding/annotation_part_finder.py:97 (AnnotationPartFinder._add)`, `semantic_digital_twin/src/semantic_digital_twin/part_finding/locating.py:92 (PartQuery.relationships)`, `semantic_digital_twin/src/semantic_digital_twin/part_finding/relationships.py:96 (PartRelationshipInspector.from_part_type)`
- Test references: `test/semantic_digital_twin_test/test_part_finding/test_locating.py:172 (test_asking_for_a_relationship_the_annotation_does_not_have_fails)`

#### `PartRelationshipInspector.from_part_type`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/relationships.py:L79-L106`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/relationships.py#L79-L106) (28 LOC)

```python
@classmethod
def from_part_type(cls, *, whole_type: type[HasParts], part_type: type[HasRootBody], name: str='') -> PartRelationshipInspector
```

**Explanation:** Resolves the `PartRelationshipInspector` on `whole_type` for `part_type`: delegates to `cls.named` if `name` is non-empty, otherwise filters `cls.all_of_type(whole_type=whole_type)` for relationships whose `part_type` is a superclass of `part_type`. Raises `NoSinglePartWholeRelationshipField` if zero or multiple relationships match.

**Parameters:**
- `whole_type`: `type[HasParts]` — A type of annotation.
- `part_type`: `type[HasRootBody]` — A type of part.
- `name`: `str` = `''` — The name of the relationship field the part goes to; found by the part's type if not given.

**Returns:** `PartRelationshipInspector` — The relationship a part of that type goes to.

**Implementation Details:**
- Key calls: `len`, `NoSinglePartWholeRelationshipField`, `cls.all_of_type`, `issubclass`, `cls.named`
- Raises: `NoSinglePartWholeRelationshipField` (If no name is given and not exactly one relationship holds parts of that type.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:156 (PartSplitter.ensure_part)`, `semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:176 (PartSplitter.split)`

#### `PartRelationshipInspector.name`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/relationships.py:L109-L113`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/relationships.py#L109-L113) (5 LOC)

```python
@property
def name(self) -> str
```

**Explanation:** Read-only property returning `self.relationship_field.field.name`.

**Returns:** `str` — The name of the field that holds the parts.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 8, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/part_finding/annotation_part_finder.py:109 (AnnotationPartFinder._add)`, `semantic_digital_twin/src/semantic_digital_twin/part_finding/relationships.py:149 (PartRelationshipInspector.held_parts)`, `semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:188 (PartSplitter.split)`
- Test references: `test/semantic_digital_twin_test/test_part_finding/test_locating.py:143 (test_a_mug_calls_for_one_optional_handle_and_one_optional_rim)`

#### `PartRelationshipInspector.part_type`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/relationships.py:L116-L120`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/relationships.py#L116-L120) (5 LOC)

```python
@property
def part_type(self) -> type[HasRootBody]
```

**Explanation:** Read-only property returning `self.relationship_field.type_endpoint`.

**Returns:** `type[HasRootBody]` — The type of annotation each part is.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 5, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/part_finding/annotation_part_finder.py:103 (AnnotationPartFinder._add)`, `semantic_digital_twin/src/semantic_digital_twin/part_finding/relationships.py:127 (PartRelationshipInspector.part_name)`
- Test references: `test/semantic_digital_twin_test/test_part_finding/test_locating.py:150 (test_a_mug_calls_for_one_optional_handle_and_one_optional_rim)`, `test/semantic_digital_twin_test/test_part_finding/test_locating.py:162 (test_a_dining_table_calls_for_any_number_of_legs)`

#### `PartRelationshipInspector.part_name`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/relationships.py:L123-L127`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/relationships.py#L123-L127) (5 LOC)

```python
@property
def part_name(self) -> str
```

**Explanation:** Read-only property returning `camel_case_to_words(self.part_type.__name__)`.

**Returns:** `str` — What a part is called in plain words, such as `"handle"`.

**Implementation Details:**
- Key calls: `camel_case_to_words`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/part_finding/vision_language.py:290 (VisionLanguagePartLocator.locate)`
- Test references: `test/semantic_digital_twin_test/test_part_finding/test_locating.py:151 (test_a_mug_calls_for_one_optional_handle_and_one_optional_rim)`

#### `PartRelationshipInspector.holds_many`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/relationships.py:L130-L134`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/relationships.py#L130-L134) (5 LOC)

```python
@property
def holds_many(self) -> bool
```

**Explanation:** Read-only property returning `self.relationship_field.is_many_to_many_relationship`.

**Returns:** `bool` — Whether the relationship holds any number of parts rather than one.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 1, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/part_finding/relationships.py:142 (PartRelationshipInspector.may_be_empty)`, `semantic_digital_twin/src/semantic_digital_twin/part_finding/relationships.py:150 (PartRelationshipInspector.held_parts)`, `semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:179 (PartSplitter.split)`
- Test references: `test/semantic_digital_twin_test/test_part_finding/test_locating.py:153 (test_a_mug_calls_for_one_optional_handle_and_one_optional_rim)`, `test/semantic_digital_twin_test/test_part_finding/test_locating.py:163 (test_a_dining_table_calls_for_any_number_of_legs)`

#### `PartRelationshipInspector.may_be_empty`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/relationships.py:L137-L142`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/relationships.py#L137-L142) (6 LOC)

```python
@property
def may_be_empty(self) -> bool
```

**Explanation:** Read-only property returning `self.relationship_field.is_optional or self.holds_many`.

**Returns:** `bool` — Whether an annotation may lack the parts of this relationship, which is the case for an optional part and for any number of parts.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/part_finding/annotation_part_finder.py:100 (AnnotationPartFinder._add)`
- Test references: `test/semantic_digital_twin_test/test_part_finding/test_locating.py:152 (test_a_mug_calls_for_one_optional_handle_and_one_optional_rim)`, `test/semantic_digital_twin_test/test_part_finding/test_locating.py:164 (test_a_dining_table_calls_for_any_number_of_legs)`

#### `PartRelationshipInspector.held_parts`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/relationships.py:L144-L152`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/relationships.py#L144-L152) (9 LOC)

```python
def held_parts(self, *, whole: HasParts) -> list[HasRootBody]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `whole`: `HasParts` — An annotation of the type this relationship belongs to.

**Returns:** `list[HasRootBody]` — The parts the annotation has in this relationship.

**Implementation Details:**
- Key calls: `list`, `getattr`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/part_finding/relationships.py:159 (PartRelationshipInspector.is_filled_in)`, `semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:159 (PartSplitter.ensure_part)`

#### `PartRelationshipInspector.is_filled_in`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/relationships.py:L154-L159`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/relationships.py#L154-L159) (6 LOC)

```python
def is_filled_in(self, *, whole: HasParts) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `whole`: `HasParts` — An annotation of the type this relationship belongs to.

**Returns:** `bool` — Whether the annotation has a part in this relationship already.

**Implementation Details:**
- Key calls: `bool`, `self.held_parts`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:179 (PartSplitter.split)`
