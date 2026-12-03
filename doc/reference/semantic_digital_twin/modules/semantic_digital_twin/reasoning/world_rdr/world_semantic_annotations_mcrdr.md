[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.reasoning.world_rdr.world_semantic_annotations_mcrdr`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr.py) (159 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 0 classes, 1 top-level functions, 1 total functions/methods (0 active, 0 test-only, 1 unreferenced)

## Overview

Generated Multi-Class Ripple Down Rules (MCRDR) classifier module whose `classify(case: World)` evaluates all registered `conditions_*` / `conclusion_*` rule pairs and unions their inferred semantic annotations into a single `set`.

## Contents

- **Top-Level Functions:** [`classify`](#classify)

## Top-Level Functions

### `classify`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr.py:L33-L159`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr.py#L33-L159) (127 LOC)

```python
def classify(case: World, **kwargs) -> Set[Union[Handle, Drawer, Door, Wardrobe, Dishwasher, Fridge, Cabinet, Oven, Sink, Cooktop, CounterTop, Sofa, Wall, ShelfLayer, CoffeeMachine, CoffeeTable, SideTable, Table]]
```

**Explanation:** Generated Multi-Class Ripple Down Rules (MCRDR) classifier for `World.semantic_annotations` that evaluates a sequence of generated `conditions_*` / `conclusion_*` rule pairs against `case` (wrapped via `create_case(..., max_recursion_idx=3)`). It accumulates all triggered semantic annotation conclusions (`Handle`, `Drawer`, `Door`, `Cabinet`, appliances, furniture, etc.) into a unified `set`.

**Parameters:**
- `case`: `World`
- `**kwargs`

**Returns:** `Set[Union[Handle, Drawer, Door, Wardrobe, Dishwasher, Fridge, Cabinet, Oven, Sink, Cooktop, CounterTop, Sofa, Wall, ShelfLayer, CoffeeMachine, CoffeeTable, SideTable, Table]]`

**Implementation Details:**
- Key calls: `conditions_289159079186754023252507394066467767351`, `conclusions.update`, `make_set`, `conclusion_289159079186754023252507394066467767351`, `conditions_206298218301184229027724450338144229416`, `conclusion_206298218301184229027724450338144229416`, `conditions_269752152718035292505919835246449120303`, `conclusion_269752152718035292505919835246449120303`, `conditions_129346935101384221720160031395011916810`, `conclusion_129346935101384221720160031395011916810` (+15 more)

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
