[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.semantic_annotations.part_whole.relationship_marker`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/relationship_marker.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/relationship_marker.py) (43 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 1 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Defines `IsPartWholeRelationship`, the dataclass field metadata marker identifying part-whole relationship fields and specifying mounting options such as `removes_part_geometry_from_whole`.

> **Module docstring:** The marker of the fields of a whole that hold its parts.

## Contents

- **Classes:** [`IsPartWholeRelationship`](#class-ispartwholerelationship) (0 methods)

## Classes

### Class `IsPartWholeRelationship`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/relationship_marker.py:L19-L43`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/relationship_marker.py#L19-L43) | **Bases:** `IsSemanticRelationship` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 44 prod, 13 test

Marks a field as holding a structural *part* of its owner (the part-whole relation).

The relation is signalled by the presence of an instance of this class in the
field's `metadata` mapping (attach it with `FieldMetadata.as_dict`), and
the instance describes how mounting a part into that field affects the whole.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `removes_part_geometry_from_whole` | `bool` | `False` | Whether mounting a part into this field removes the part's volume from the whole's collision and visual geometry.  This is a property of the relation rather than of the part: the same `semantic_digital_twin.semantic_annotations.semantic_annotations.EntryWay` cuts the wall it is an aperture of, but not the door whose passage it marks. |
| `mounts_part_on_parent_of_whole` | `bool` | `False` | Whether a part mounted into this field hangs from the entity the whole hangs from instead of from the whole itself, so that it stays in place when the whole moves on its own joint, as the passage a door covers stays when the door swings open. |

*No methods defined directly on this class (pure data/enum/marker class).*
