[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.semantic_annotations.usd_semantics`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/usd_semantics.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/usd_semantics.py) (31 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 1 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Defines `USDSemanticLabels` (a `HasRootBody` annotation) that preserves open-vocabulary `UsdSemantics.LabelsAPI` taxonomy/label lists authored on USD prims without forcing them into a fixed domain ontology.

## Contents

- **Classes:** [`USDSemanticLabels`](#class-usdsemanticlabels) (0 methods)

## Classes

### Class `USDSemanticLabels`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/usd_semantics.py:L10-L31`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/usd_semantics.py#L10-L31) | **Bases:** `HasRootBody` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 2 prod, 4 test

The semantic labels a USD prim carries under one `UsdSemantics.LabelsAPI`
taxonomy, attached to the Body a USD-reading parser built for that prim. A prim with
labels in several taxonomies (e.g. `"class"` and `"category"`) gets one of these
per taxonomy.

Unlike the domain-specific annotations in `semantic_annotations.py` (`Furniture`,
`Room`, ...), a taxonomy's labels are open-vocabulary strings authored by whoever
modelled the USD asset, not a fixed set this codebase defines - this type only
carries them, it does not interpret them.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `taxonomy` | `str` | `field(kw_only=True)` | The taxonomy (label namespace, e.g. `"class"`) these labels were authored under. |
| `labels` | `list[str]` | `field(kw_only=True)` | The labels authored under this taxonomy (e.g. `["chair", "furniture"]`). |

*No methods defined directly on this class (pure data/enum/marker class).*
