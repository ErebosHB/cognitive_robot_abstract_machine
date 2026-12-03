[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.adapters.partnet_mobility_dataset.semantic_annotations`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/semantic_annotations.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/semantic_annotations.py) (18 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 1 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Defines the base `PartNetLabel` semantic annotation class inherited by all generated PartNet-Mobility part annotation types.

## Contents

- **Classes:** [`PartNetLabel`](#class-partnetlabel) (0 methods)

## Classes

### Class `PartNetLabel`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/semantic_annotations.py:L9-L18`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/partnet_mobility_dataset/semantic_annotations.py#L9-L18) | **Bases:** `HasRootBody` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 50 prod, 0 test

Represents a label in the Partnet Mobility dataset semantic annotation hierarchy.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `labels` | `ClassVar[set[str]]` | `set()` | The actual names that represent this in the PartNet Mobility dataset semantics.txt files. |

*No methods defined directly on this class (pure data/enum/marker class).*
