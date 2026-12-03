[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.semantic_annotations.qualities.relationship_marker`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/relationship_marker.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/relationship_marker.py) (24 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 1 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Defines `IsQualityRelationship`, the dataclass field metadata marker tagging fields on `HasQualities` annotations that hold `Quality` instances.

> **Module docstring:** The marker of the fields of an annotation that hold its qualities.

## Contents

- **Classes:** [`IsQualityRelationship`](#class-isqualityrelationship) (0 methods)

## Classes

### Class `IsQualityRelationship`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/relationship_marker.py:L19-L24`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/relationship_marker.py#L19-L24) | **Bases:** `IsSemanticRelationship` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 50 prod, 4 test

Marks a field as holding a
`semantic_digital_twin.semantic_annotations.qualities.quality.Quality` of its
owner.

*No methods defined directly on this class (pure data/enum/marker class).*
