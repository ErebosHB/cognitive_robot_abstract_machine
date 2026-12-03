[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.pipeline.part_finding`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/part_finding.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/part_finding.py) (68 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 2 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Provides `FindParts` and `SplitPartFromShape` pipeline `Step` adapters that bridge `semantic_digital_twin.part_finding` into composable `Pipeline` runs by invoking `finder.find_parts` or `splitter.ensure_part` across all world semantic annotations matching `whole_type`.

> **Module docstring:** Pipeline steps that give annotations their parts, see
`semantic_digital_twin.part_finding`.

## Contents

- **Classes:** [`FindParts`](#class-findparts) (1 methods), [`SplitPartFromShape`](#class-splitpartfromshape) (1 methods)

## Classes

### Class `FindParts`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/part_finding.py:L26-L45`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/part_finding.py#L26-L45) | **Bases:** `Step` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 2 test

Gives every annotation of a type the parts its part-whole relationships call for and
it does not have yet.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `whole_type` | `type[HasParts]` | *(required)* | The type of annotation whose parts are found. |
| `finder` | `AnnotationPartFinder` | `field(default_factory=AnnotationPartFinder)` | Finds the parts of each annotation. |

#### `FindParts._apply`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/part_finding.py:L42-L45`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/part_finding.py#L42-L45) (4 LOC)

```python
def _apply(self, world: World) -> World
```

**Explanation:** Pipeline step implementation that queries `world` for all semantic annotations matching `self.whole_type` via `world.get_semantic_annotations_by_type` and invokes `self.finder.find_parts(whole=whole)` on each match to discover and attach structural parts.

**Parameters:**
- `world`: `World`

**Returns:** `World`

**Implementation Details:**
- Key calls: `world.get_semantic_annotations_by_type`, `self.finder.find_parts`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.pipeline.pipeline.Step._apply) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.pipeline.pipeline.Step._apply`

### Class `SplitPartFromShape`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/part_finding.py:L49-L68`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/part_finding.py#L49-L68) | **Bases:** `Step` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 3 test

Gives every annotation of a type that has no such part yet the part its shape has,
as a body of its own.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `whole_type` | `type[HasParts]` | *(required)* | The type of annotation whose shapes are split. |
| `splitter` | `PartSplitter` | *(required)* | Splits the part off each annotation's shape. |

#### `SplitPartFromShape._apply`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/pipeline/part_finding.py:L65-L68`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/pipeline/part_finding.py#L65-L68) (4 LOC)

```python
def _apply(self, world: World) -> World
```

**Explanation:** Pipeline step implementation that iterates over all semantic annotations of type `self.whole_type` in `world` and calls `self.splitter.ensure_part(whole=whole)` to split or materialize missing part geometry from the whole's shape.

**Parameters:**
- `world`: `World`

**Returns:** `World`

**Implementation Details:**
- Key calls: `world.get_semantic_annotations_by_type`, `self.splitter.ensure_part`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.pipeline.pipeline.Step._apply) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.pipeline.pipeline.Step._apply`
