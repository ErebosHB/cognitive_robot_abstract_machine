[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.semantic_annotations.part_whole.egg_parts`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/egg_parts.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/egg_parts.py) (77 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 3 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Defines part-whole mixins for anatomical egg parts (`HasShell`, `HasAlbumen`, `HasYolk`), using `IsPartWholeRelationship` metadata markers on dataclass fields.

> **Module docstring:** Mixins for the parts of an egg: its shell, which covers nuts and seeds too, its albumen
and its yolk.

## Contents

- **Classes:** [`HasShell`](#class-hasshell) (0 methods), [`HasAlbumen`](#class-hasalbumen) (0 methods), [`HasYolk`](#class-hasyolk) (0 methods)

## Classes

### Class `HasShell`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/egg_parts.py:L33-L45`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/egg_parts.py#L33-L45) | **Bases:** `HasParts`, `Mixin` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 2 prod, 0 test

A mixin class for semantic annotations that have a shell.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `shell` | `Shell \| None` | `field(default=None, hash=False, metadata=IsPartWholeRelationship().as_dict())` | The shell of the semantic annotation. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasAlbumen`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/egg_parts.py:L49-L61`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/egg_parts.py#L49-L61) | **Bases:** `HasParts`, `Mixin` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 2 prod, 0 test

A mixin class for semantic annotations that have an albumen.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `albumen` | `Albumen \| None` | `field(default=None, hash=False, metadata=IsPartWholeRelationship().as_dict())` | The albumen of the semantic annotation. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasYolk`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/egg_parts.py:L65-L77`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/egg_parts.py#L65-L77) | **Bases:** `HasParts`, `Mixin` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 2 prod, 0 test

A mixin class for semantic annotations that have a yolk.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `yolk` | `Yolk \| None` | `field(default=None, hash=False, metadata=IsPartWholeRelationship().as_dict())` | The yolk of the semantic annotation. |

*No methods defined directly on this class (pure data/enum/marker class).*
