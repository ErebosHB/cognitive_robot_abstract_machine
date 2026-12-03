[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.semantic_annotations.qualities.mixins`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/mixins.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/mixins.py) (99 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 4 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Defines quality-bearing mixins (`HasRipeness`, `HasMassDensity`, `HasMaterialElasticity`, `HasPhysicalThickness`) that attach typed `Quality` fields annotated with `IsQualityRelationship` metadata to semantic annotations.

> **Module docstring:** Mixins for each kind of quality an annotation can have, such as the ripeness of a fruit
or the mass density of its flesh.

## Contents

- **Classes:** [`HasRipeness`](#class-hasripeness) (0 methods), [`HasMassDensity`](#class-hasmassdensity) (0 methods), [`HasMaterialElasticity`](#class-hasmaterialelasticity) (0 methods), [`HasPhysicalThickness`](#class-hasphysicalthickness) (0 methods)

## Classes

### Class `HasRipeness`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/mixins.py:L30-L42`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/mixins.py#L30-L42) | **Bases:** `HasQualities`, `Mixin` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 2 prod, 3 test

A mixin class for semantic annotations that ripen.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `ripeness` | `Ripeness \| None` | `field(default=None, hash=False, metadata=IsQualityRelationship().as_dict())` | How far the semantic annotation has ripened, or `None` when that is unknown. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasMassDensity`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/mixins.py:L49-L61`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/mixins.py#L49-L61) | **Bases:** `HasQualities`, `Mixin` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 1 prod, 3 test

A mixin class for semantic annotations made of a material with a mass density.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `mass_density` | `MassDensity \| None` | `field(default=None, hash=False, metadata=IsQualityRelationship().as_dict())` | The mass density of the semantic annotation's material, or `None` when that is unknown. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasMaterialElasticity`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/mixins.py:L65-L79`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/mixins.py#L65-L79) | **Bases:** `HasMassDensity`, `Mixin` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 2 prod, 3 test

A mixin class for semantic annotations made of an elastic material, which, being
matter, also has a mass density.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `material_elasticity` | `MaterialElasticity \| None` | `field(default=None, hash=False, metadata=IsQualityRelationship().as_dict())` | The elasticity of the semantic annotation's material, or `None` when that is unknown. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasPhysicalThickness`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/mixins.py:L86-L99`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/mixins.py#L86-L99) | **Bases:** `HasQualities`, `Mixin` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 3 prod, 3 test

A mixin class for semantic annotations that are the outer covering of an object,
such as the peel of a fruit or the shell of an egg.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `physical_thickness` | `PhysicalThickness \| None` | `field(default=None, hash=False, metadata=IsQualityRelationship().as_dict())` | How thick the semantic annotation is, or `None` when that is unknown. |

*No methods defined directly on this class (pure data/enum/marker class).*
