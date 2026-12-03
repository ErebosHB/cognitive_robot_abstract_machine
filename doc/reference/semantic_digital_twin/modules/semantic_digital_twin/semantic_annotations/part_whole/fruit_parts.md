[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.semantic_annotations.part_whole.fruit_parts`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/fruit_parts.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/fruit_parts.py) (161 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 8 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Defines part-whole mixins for anatomical fruit parts (such as peel, flesh, seeds, core, stem, and rind) marked with `IsPartWholeRelationship` field metadata.

> **Module docstring:** Mixins for each anatomical part of a fruit, such as its peel, flesh or seeds.

## Contents

- **Classes:** [`HasPeel`](#class-haspeel) (0 methods), [`HasFlesh`](#class-hasflesh) (0 methods), [`HasCore`](#class-hascore) (0 methods), [`HasSeeds`](#class-hasseeds) (0 methods), [`HasStem`](#class-hasstem) (0 methods), [`HasPit`](#class-haspit) (0 methods), [`HasSeedChamber`](#class-hasseedchamber) (0 methods), [`HasPith`](#class-haspith) (0 methods)

## Classes

### Class `HasPeel`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/fruit_parts.py:L37-L49`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/fruit_parts.py#L37-L49) | **Bases:** `HasParts`, `Mixin` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 10 prod, 0 test

A mixin class for semantic annotations that have a peel.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `peel` | `Peel \| None` | `field(default=None, hash=False, metadata=IsPartWholeRelationship().as_dict())` | The peel of the semantic annotation. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasFlesh`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/fruit_parts.py:L53-L65`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/fruit_parts.py#L53-L65) | **Bases:** `HasParts`, `Mixin` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 9 prod, 0 test

A mixin class for semantic annotations that have flesh.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `flesh` | `Flesh \| None` | `field(default=None, hash=False, metadata=IsPartWholeRelationship().as_dict())` | The flesh of the semantic annotation. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasCore`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/fruit_parts.py:L69-L81`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/fruit_parts.py#L69-L81) | **Bases:** `HasParts`, `Mixin` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 2 prod, 0 test

A mixin class for semantic annotations that have a core.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `core` | `Core \| None` | `field(default=None, hash=False, metadata=IsPartWholeRelationship().as_dict())` | The core of the semantic annotation. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasSeeds`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/fruit_parts.py:L85-L97`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/fruit_parts.py#L85-L97) | **Bases:** `HasParts`, `Mixin` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 3 prod, 0 test

A mixin class for semantic annotations that have separate seeds.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `seeds` | `list[Seed]` | `field(default_factory=list, hash=False, metadata=IsPartWholeRelationship().as_dict())` | The seeds of the semantic annotation. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasStem`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/fruit_parts.py:L101-L113`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/fruit_parts.py#L101-L113) | **Bases:** `HasParts`, `Mixin` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 3 prod, 0 test

A mixin class for semantic annotations that have a stem.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `stem` | `Stem \| None` | `field(default=None, hash=False, metadata=IsPartWholeRelationship().as_dict())` | The stem of the semantic annotation. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasPit`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/fruit_parts.py:L117-L129`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/fruit_parts.py#L117-L129) | **Bases:** `HasParts`, `Mixin` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 3 prod, 0 test

A mixin class for semantic annotations that have a pit.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `pit` | `Pit \| None` | `field(default=None, hash=False, metadata=IsPartWholeRelationship().as_dict())` | The pit of the semantic annotation. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasSeedChamber`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/fruit_parts.py:L133-L145`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/fruit_parts.py#L133-L145) | **Bases:** `HasParts`, `Mixin` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 3 prod, 0 test

A mixin class for semantic annotations that have a seed chamber.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `seed_chamber` | `SeedChamber \| None` | `field(default=None, hash=False, metadata=IsPartWholeRelationship().as_dict())` | The seed chamber of the semantic annotation. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasPith`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/fruit_parts.py:L149-L161`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/fruit_parts.py#L149-L161) | **Bases:** `HasParts`, `Mixin` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 2 prod, 0 test

A mixin class for semantic annotations that have a pith.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `pith` | `Pith \| None` | `field(default=None, hash=False, metadata=IsPartWholeRelationship().as_dict())` | The pith of the semantic annotation. |

*No methods defined directly on this class (pure data/enum/marker class).*
