[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.part_finding.annotation_part_finder`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/annotation_part_finder.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/annotation_part_finder.py) (109 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Implements `AnnotationPartFinder`, which inspects unfilled part-whole relationships on a `HasParts` annotation, delegates mesh-level localization to a `PartLocator`, splits each located part into its own `Body`, and attaches it to both the `World` and the parent annotation.

> **Module docstring:** Giving an annotation the parts its part-whole relationships call for, found in the shape
of its root body and split off into bodies and annotations of their own.

## Contents

- **Classes:** [`AnnotationPartFinder`](#class-annotationpartfinder) (2 methods)

## Classes

### Class `AnnotationPartFinder`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/annotation_part_finder.py:L28-L109`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/annotation_part_finder.py#L28-L109) | **Decorators:** `@dataclass` | **Class references:** 2 prod, 7 test

Gives an annotation with a root body the parts its part-whole relationships call for
and it does not have yet.

A part the annotation may lack -- an optional one, or one of any number -- is only
added when the locator is at least `minimum_confidence` sure of it; a part the
annotation requires is added whenever it is found.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `locator` | `PartLocator` | `field(default_factory=RemotePartLocator)` | Finds the parts' faces in the shape of the annotation's root body. |
| `minimum_confidence` | `float` | `0.5` | How sure the locator has to be of a part the annotation may lack for it to be added.  With the default locator the confidence is the share of the views showing the part that agree on it; every handle that was found correctly in the handle finder benchmark had at least 0.5. |
| `decomposer` | `MeshDecomposer \| None` | `None` | Gives the parts and the rest new collision shapes, for annotations whose root body's collision shapes differ from its visual shapes; see `semantic_digital_twin.part_finding.splitting.PartSplitter.decomposer`. |

#### `AnnotationPartFinder.find_parts`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/annotation_part_finder.py:L59-L84`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/annotation_part_finder.py#L59-L84) (26 LOC)

```python
def find_parts(self, *, whole: HasParts) -> list[HasRootBody]
```

**Explanation:** Finds all unfilled part-whole relationships on `whole` via `PartRelationshipInspector.all_of_type`, extracts `whole.root.visual or whole.root.collision`, and builds a `PartQuery.from_mesh`. Invokes `self.locator.locate(query)`, delegates each `LocatedPart` to `self._add` to split and attach it, and returns the list of newly added part annotations.

**Contract (Docstring):** Find the parts the annotation lacks in the shape of its root body, split each
off into a body of its own, and add it to the annotation.

**Parameters:**
- `whole`: `HasParts` — The annotation, whose root is a body.

**Returns:** `list[HasRootBody]` — The parts added, in the order of the annotation's part-whole relationships.

**Implementation Details:**
- Key calls: `self.locator.locate`, `self._add`, `parts.append`, `PartQuery.from_mesh`, `type`, `PartRelationshipInspector.all_of_type`, `relationship.is_filled_in`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 5)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/pipeline/part_finding.py:44 (FindParts._apply)`
- Test references: `test/semantic_digital_twin_test/test_part_finding/test_locating.py:287 (test_a_found_handle_becomes_the_mugs_handle)`, `test/semantic_digital_twin_test/test_part_finding/test_locating.py:310 (test_an_optional_part_the_locator_is_unsure_of_is_left_out)`, `test/semantic_digital_twin_test/test_part_finding/test_locating.py:321 (test_a_part_the_annotation_has_already_is_not_looked_for)`, `test/semantic_digital_twin_test/test_part_finding/test_locating.py:326 (test_a_part_the_annotation_has_already_is_not_looked_for)`, `test/semantic_digital_twin_test/test_part_finding/test_locating.py:339 (test_each_located_leg_becomes_a_leg_of_the_table)`

#### `AnnotationPartFinder._add`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/part_finding/annotation_part_finder.py:L86-L109`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/part_finding/annotation_part_finder.py#L86-L109) (24 LOC)

```python
def _add(self, whole: HasParts, query: PartQuery, located: LocatedPart) -> HasRootBody | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `whole`: `HasParts` — The annotation the part was located in.
- `query`: `PartQuery` — The query the part was located for.
- `located`: `LocatedPart` — The part.

**Returns:** `HasRootBody | None` — The part, split off the annotation's root body and added to the annotation; `None` if the annotation may lack it and the locator is not sure enough of it, or nothing of it is left in the body's shape.

**Implementation Details:**
- Key calls: `splitter.split`, `PartSplitter`, `LocatedFacesFinder`, `PartRelationshipInspector.named`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/part_finding/annotation_part_finder.py:81 (AnnotationPartFinder.find_parts)`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_annotation_rules.py:79 (FurnitureUnderTest.add)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_annotation_rules.py:88 (FurnitureUnderTest.add_without_geometry)`
